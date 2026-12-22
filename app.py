
"""LinkAman Flask application. Model artifacts and feature extractor are inference-only."""
from __future__ import annotations

import importlib.util
import json
import logging
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

from config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("linkaman")


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    model_dir = Path(app.config["MODEL_DIR"]).resolve()
    feature_module_path = str(model_dir)

    if feature_module_path not in sys.path:
        sys.path.insert(0, feature_module_path)

    # Memuat informasi model
    try:
        with (model_dir / "model_card.json").open(encoding="utf-8") as f:
            app.extensions["linkaman_model_card"] = json.load(f)
    except Exception:
        logger.exception("Gagal membaca model_card.json")
        app.extensions["linkaman_model_card"] = {}

    default_bundle_dir = (Path(__file__).resolve().parent / "models" / "flask_bundle").resolve()

    # Memuat model dan feature extractor tanpa training ulang
    try:
        if model_dir == default_bundle_dir:
            from models.flask_bundle import linkaman_features as lf
        else:
            spec = importlib.util.spec_from_file_location(
                "linkaman_features", model_dir / "linkaman_features.py"
            )
            if spec is None or spec.loader is None:
                raise RuntimeError(f"Gagal memuat linkaman_features.py dari {model_dir}")
            lf = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(lf)

        with (model_dir / "feature_columns.json").open(encoding="utf-8") as f:
            feature_columns = json.load(f)

        if feature_columns != lf.FEATURE_COLUMNS:
            raise RuntimeError(
                "Urutan feature_columns.json tidak sama dengan FEATURE_COLUMNS."
            )

        model = joblib.load(model_dir / "best_model.joblib")

        if list(getattr(model, "feature_names_in_", [])) != feature_columns:
            raise RuntimeError(
                "Fitur model tidak cocok dengan feature_columns.json."
            )

        if int(getattr(model, "n_features_in_", -1)) != len(feature_columns):
            raise RuntimeError("Jumlah fitur model tidak sesuai.")

        classes = list(model.classes_)

        if 1 not in classes:
            raise RuntimeError("Model tidak memiliki kelas phishing (1).")

        if not hasattr(model, "predict_proba"):
            raise RuntimeError("Model tidak menyediakan predict_proba().")

        app.extensions["linkaman_model"] = model
        app.extensions["linkaman_features"] = lf
        app.extensions["linkaman_columns"] = feature_columns

        logger.info(
            "Random Forest model berhasil dimuat; %d fitur.",
            len(feature_columns)
        )

    except Exception as exc:
        logger.exception("Gagal memuat model LinkAman")
        app.extensions["linkaman_model_error"] = str(exc)

    # Konfigurasi database
    db_path = Path(app.config["DATABASE_PATH"])
    db_path.parent.mkdir(parents=True, exist_ok=True)

    def db_connect():
        conn = sqlite3.connect(str(db_path), timeout=10)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def init_db():
        with db_connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS scan_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    url TEXT NOT NULL,
                    prediction TEXT NOT NULL,
                    label INTEGER NOT NULL,
                    phishing_probability REAL,
                    scanned_at DATETIME NOT NULL
                )
            """)

            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_scan_scanned_at
                ON scan_history(scanned_at DESC)
            """)

            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_scan_prediction
                ON scan_history(prediction)
            """)

    init_db()

    def model_ready():
        return "linkaman_model" in app.extensions

    def json_error(message, status):
        return jsonify({
            "success": False,
            "error": message
        }), status

    # Halaman dashboard
    @app.get("/")
    def dashboard():
        return render_template("index.html", active="dashboard")

    # Halaman riwayat
    @app.get("/history")
    def history_page():
        return render_template("history.html", active="history")

    # Halaman evaluasi
    @app.get("/evaluation")
    def evaluation_page():
        return render_template("evaluation.html", active="evaluation")

    # Halaman tentang aplikasi
    @app.get("/about")
    def about_page():
        return render_template("about.html", active="about")

    # API prediksi URL
    @app.post("/api/predict")
    def predict():

        if not model_ready():
            return json_error(
                "Model belum dapat dimuat. Periksa dependensi dan konfigurasi server.",
                503
            )

        if not request.is_json:
            return json_error(
                "Request harus menggunakan Content-Type application/json.",
                415
            )

        payload = request.get_json(silent=True)

        if not isinstance(payload, dict):
            return json_error("Format JSON tidak valid.", 400)

        raw_url = payload.get("url")

        if not isinstance(raw_url, str) or not raw_url.strip():
            return json_error("URL wajib diisi.", 400)

        raw_url = raw_url.strip()

        if len(raw_url) > 2048:
            return json_error(
                "URL terlalu panjang. Maksimal 2048 karakter.",
                400
            )

        # Validasi skema URL.
        # Hanya HTTP dan HTTPS yang diperbolehkan jika skema ditulis.
        scheme_match = re.match(
            r"^([A-Za-z][A-Za-z0-9+.-]*):",
            raw_url
        )

        if scheme_match:
            supplied_scheme = scheme_match.group(1).lower()

            if supplied_scheme not in ("http", "https"):
                return json_error(
                    "Hanya URL HTTP atau HTTPS yang dapat diperiksa.",
                    422
                )

            # Skema harus ditulis lengkap, misalnya https://
            if not raw_url.lower().startswith(("http://", "https://")):
                return json_error(
                    "Format URL tidak valid. Gunakan http:// atau https://.",
                    422
                )

        # Jika skema tidak diberikan, tambahkan HTTP.
        url = (
            raw_url
            if raw_url.lower().startswith(("http://", "https://"))
            else "http://" + raw_url
        )

        lf = app.extensions["linkaman_features"]

        if not lf.is_valid_url(url):
            return json_error(
                "URL tidak valid. Gunakan alamat dengan skema http:// atau https://.",
                422
            )

        try:
            parsed = urlsplit(url)

            if (
                parsed.scheme.lower() not in ("http", "https")
                or not parsed.hostname
            ):
                return json_error(
                    "Hanya URL HTTP atau HTTPS yang dapat diperiksa.",
                    422
                )

            # Memastikan format port valid jika port dicantumkan.
            try:
                parsed.port
            except ValueError:
                return json_error("Port URL tidak valid.", 422)

            # Ekstraksi fitur menggunakan modul asli.
            features = lf.extract_features(url)

            columns = app.extensions["linkaman_columns"]

            if list(features.keys()) != columns:
                raise RuntimeError(
                    "Urutan fitur hasil ekstraksi tidak sesuai."
                )

            frame = pd.DataFrame(
                [features],
                columns=columns
            )

            if frame.shape != (1, len(columns)):
                raise RuntimeError(
                    "Dimensi fitur tidak sesuai dengan model."
                )

            # Prediksi menggunakan model Random Forest yang sudah dilatih.
            model = app.extensions["linkaman_model"]

            label = int(model.predict(frame)[0])

            class_index = list(model.classes_).index(1)

            probability = float(
                model.predict_proba(frame)[0, class_index]
            )

            prediction = (
                "phishing" if label == 1 else "legitimate"
            )

            scanned_at = datetime.now(
                timezone.utc
            ).isoformat(timespec="seconds")

            # Simpan hasil pemeriksaan ke database.
            with db_connect() as conn:
                cursor = conn.execute(
                    """
                    INSERT INTO scan_history
                    (url, prediction, label, phishing_probability, scanned_at)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        url,
                        prediction,
                        label,
                        probability,
                        scanned_at
                    )
                )

                scan_id = cursor.lastrowid

            return jsonify({
                "success": True,
                "data": {
                    "id": scan_id,
                    "url": url,
                    "prediction": prediction,
                    "label": label,
                    "phishing_probability": probability,
                    "scanned_at": scanned_at
                }
            })

        except Exception:
            logger.exception("Inference gagal")

            return json_error(
                "Pemeriksaan gagal diproses. Silakan coba kembali.",
                500
            )

    # API mengambil riwayat pemeriksaan
    @app.get("/api/history")
    def get_history():

        try:
            page = max(
                1,
                int(request.args.get("page", 1))
            )

            per_page = min(
                100,
                max(1, int(request.args.get("per_page", 10)))
            )

        except ValueError:
            return json_error(
                "Parameter pagination harus berupa angka.",
                400
            )

        search = request.args.get("search", "").strip()[:2048]
        status = request.args.get("status", "all").lower()

        if status not in ("all", "phishing", "legitimate"):
            return json_error("Filter status tidak dikenal.", 400)

        clauses = []
        params = []

        if search:
            clauses.append("url LIKE ?")
            params.append(f"%{search}%")

        if status != "all":
            clauses.append("prediction = ?")
            params.append(status)

        where = (
            " WHERE " + " AND ".join(clauses)
            if clauses else ""
        )

        with db_connect() as conn:

            total = conn.execute(
                "SELECT COUNT(*) FROM scan_history" + where,
                params
            ).fetchone()[0]

            rows = conn.execute(
                """
                SELECT *
                FROM scan_history
                """
                + where
                + " ORDER BY id DESC LIMIT ? OFFSET ?",
                [
                    *params,
                    per_page,
                    (page - 1) * per_page
                ]
            ).fetchall()

        return jsonify({
            "success": True,
            "data": [dict(row) for row in rows],
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total": total,
                "pages": (total + per_page - 1) // per_page
            }
        })

    # API detail riwayat
    @app.get("/api/history/<int:scan_id>")
    def history_detail(scan_id):

        with db_connect() as conn:
            row = conn.execute(
                "SELECT * FROM scan_history WHERE id = ?",
                (scan_id,)
            ).fetchone()

        if row is None:
            return json_error(
                "Riwayat pemeriksaan tidak ditemukan.",
                404
            )

        return jsonify({
            "success": True,
            "data": dict(row)
        })

    # API menghapus satu riwayat
    @app.delete("/api/history/<int:scan_id>")
    def delete_history_item(scan_id):

        with db_connect() as conn:
            cur = conn.execute(
                "DELETE FROM scan_history WHERE id = ?",
                (scan_id,)
            )

        if cur.rowcount == 0:
            return json_error(
                "Riwayat pemeriksaan tidak ditemukan.",
                404
            )

        return jsonify({
            "success": True,
            "message": "Riwayat berhasil dihapus."
        })

    # API menghapus seluruh riwayat
    @app.delete("/api/history")
    def delete_all_history():

        with db_connect() as conn:
            conn.execute("DELETE FROM scan_history")

        return jsonify({
            "success": True,
            "message": "Seluruh riwayat berhasil dihapus."
        })

    # API statistik dashboard
    @app.get("/api/stats")
    def stats():

        with db_connect() as conn:

            row = conn.execute("""
                SELECT
                    COUNT(*) total,
                    COALESCE(
                        SUM(CASE WHEN label = 1 THEN 1 ELSE 0 END),
                        0
                    ) phishing,
                    COALESCE(
                        SUM(CASE WHEN label = 0 THEN 1 ELSE 0 END),
                        0
                    ) legitimate
                FROM scan_history
            """).fetchone()

            latest = conn.execute("""
                SELECT
                    id,
                    url,
                    prediction,
                    label,
                    phishing_probability,
                    scanned_at
                FROM scan_history
                ORDER BY id DESC
                LIMIT 5
            """).fetchall()

        total = row["total"]

        return jsonify({
            "success": True,
            "data": {
                "total_scans": total,
                "phishing_count": row["phishing"],
                "legitimate_count": row["legitimate"],
                "phishing_percentage": (
                    row["phishing"] / total * 100
                    if total else 0
                ),
                "recent_scans": [
                    dict(item) for item in latest
                ]
            }
        })

    # API evaluasi model
    @app.get("/api/evaluation")
    def evaluation():

        card = app.extensions.get("linkaman_model_card", {})
        logger.info(
            "Model %s dimuat dari %s | set fitur: %s | %d fitur.",
            type(model.steps[-1][1]).__name__,
            model_dir,
            card.get("feature_set", "tidak tercatat (model lama)"),
            len(feature_columns),
        )

        random_split = card.get(
            "test_metrics_random_split",
            {}
        )

        domain_split = card.get(
            "test_metrics_domain_split",
            {}
        )

        def metrics(source):
            return {
                "accuracy": source.get("Accuracy"),
                "precision": source.get("Precision (phishing)"),
                "recall": source.get("Recall (phishing)"),
                "f1_score": source.get("F1 (phishing)"),
                "roc_auc": source.get("ROC-AUC")
            }

        confusion = None

        if all(
            key in domain_split
            for key in ("TN", "FP", "FN", "TP")
        ):
            confusion = {
                key: int(domain_split[key])
                for key in ("TN", "FP", "FN", "TP")
            }

        return jsonify({
            "success": True,
            "data": {
                "best_model": card.get("best_model"),
                "selection_rule": card.get("selection_rule"),

                "random_split": {
                    "metrics": metrics(random_split),
                    "sample_count": card.get("n_test")
                },

                "domain_split": {
                    "metrics": metrics(domain_split),
                    "confusion_matrix": confusion
                },

                "algorithms": [
                    {
                        "name": "Logistic Regression",
                        "available": False,
                        "metrics": None
                    },
                    {
                        "name": "Random Forest",
                        "available": bool(
                            random_split or domain_split
                        ),
                        "random_split": metrics(random_split),
                        "domain_split": metrics(domain_split)
                    },
                    {
                        "name": "Support Vector Machine",
                        "available": False,
                        "metrics": None
                    }
                ],

                "source": "models/flask_bundle/model_card.json"
            }
        })

    # API pemeriksaan status model
    @app.get("/api/health")
    def health():

        return jsonify({
            "success": True,
            "model_loaded": model_ready()
        })

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
