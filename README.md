# LinkAman

Aplikasi web Flask untuk mengklasifikasikan indikasi phishing berdasarkan karakteristik URL. Inference menggunakan artefak Random Forest hasil penelitian yang disediakan; aplikasi tidak melakukan training ulang dan tidak mengunjungi URL yang diperiksa.

## Teknologi

- Python, Flask, Jinja2
- HTML5, CSS3, JavaScript
- SQLite
- pandas, NumPy, scikit-learn, Joblib, tldextract
- pytest

## Struktur proyek

```text
LinkAman/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── design.md
├── models/flask_bundle/
│   ├── app_example.py
│   ├── best_model.joblib
│   ├── feature_columns.json
│   ├── linkaman_features.py
│   └── model_card.json
├── database/
├── templates/
├── static/css/style.css
├── static/js/
└── tests/
```

File model dan modul ekstraksi pada `models/flask_bundle/` adalah file sumber yang diberikan. Jangan mengedit atau menyimpan ulang file tersebut.

## Persyaratan Python dan kompatibilitas

`model_card.json` mencatat Python 3.13.18, scikit-learn 1.6.1, pandas 2.2.3, NumPy 2.4.6, dan tldextract 5.4.0. Gunakan versi Python 3.13 dan dependency yang tercatat, khususnya scikit-learn 1.6.1 untuk menghindari peringatan versi saat memuat model. Python patch version dapat berbeda; validasi inference tetap wajib dilakukan.

## Instalasi

Buat virtual environment:

```bash
python -m venv .venv
```

Aktifkan di Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Aktifkan di macOS/Linux:

```bash
source .venv/bin/activate
```

Pasang dependency:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> Jika instalasi offline, siapkan wheel dependency pada mesin yang memiliki akses internet lalu instal dari direktori wheel. Jangan mengganti versi scikit-learn tanpa menguji kompatibilitas model.

## Menjalankan aplikasi

Windows PowerShell:

```powershell
$env:LINKAMAN_SECRET_KEY = "ganti-dengan-secret-lokal"
python app.py
```

macOS/Linux:

```bash
export LINKAMAN_SECRET_KEY="ganti-dengan-secret-lokal"
python app.py
```

Buka `http://127.0.0.1:5000`. Server hanya bind ke localhost secara default. Database SQLite dibuat otomatis di `database/linkaman.db`. Untuk lokasi database/model khusus, gunakan `LINKAMAN_DATABASE` dan `LINKAMAN_MODEL_DIR`.

## Model inference

Aplikasi memuat `best_model.joblib` satu kali ketika Flask app dibuat. Kolom dari `feature_columns.json` divalidasi terhadap `FEATURE_COLUMNS` dan `feature_names_in_` model. Ekstraksi dilakukan hanya melalui `linkaman_features.extract_features()`. Probabilitas phishing diambil berdasarkan posisi kelas `1` pada `model.classes_`, bukan mengasumsikan indeks kolom tertentu.

Tidak ada training, tuning, perubahan label mapping, perubahan fitur, API reputasi URL, atau request keluar ke URL yang dimasukkan.

## Endpoint API

| Method | Endpoint            | Fungsi                                                |
| ------ | ------------------- | ----------------------------------------------------- |
| POST   | `/api/predict`      | Prediksi URL dan simpan riwayat                       |
| GET    | `/api/history`      | Riwayat dengan `page`, `per_page`, `search`, `status` |
| GET    | `/api/history/<id>` | Detail riwayat                                        |
| DELETE | `/api/history/<id>` | Hapus satu riwayat                                    |
| DELETE | `/api/history`      | Hapus seluruh riwayat                                 |
| GET    | `/api/stats`        | Statistik dari SQLite                                 |
| GET    | `/api/evaluation`   | Evaluasi yang tersedia pada model card                |
| GET    | `/api/health`       | Status pemuatan model                                 |

Contoh request:

```bash
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com"}'
```

## Database

Tabel `scan_history` menyimpan id, URL, prediction, label, phishing_probability, dan scanned_at. Semua query menggunakan parameter binding. Timestamp disimpan sebagai ISO-8601 UTC.

## Evaluasi

Halaman evaluasi menggunakan angka asli pada `models/flask_bundle/model_card.json`. Saat ini file tersebut hanya menyediakan metrik Random Forest. Hasil evaluasi Logistic Regression dan SVM tidak ditampilkan sebagai angka karena file metrik pembanding tidak disertakan. Confusion matrix Domain Split tersedia dan ditampilkan.

## Pengujian

```bash
pytest -q
```

Tes mencakup halaman, validasi API, statistik, data evaluasi, kecocokan prediksi endpoint dengan prediksi langsung model, dan penyimpanan riwayat. Tes inference akan dilewati jika dependency/model belum dapat dimuat.

## Catatan keamanan

- Legitimate bukan jaminan URL aman.
- Model menganalisis karakteristik URL saja; bukan isi HTML atau reputasi domain.
- URL tidak pernah dikunjungi oleh backend.
- Ganti `LINKAMAN_SECRET_KEY` untuk deployment; jangan gunakan development secret di lingkungan publik.
- Tambahkan autentikasi, proteksi CSRF sesuai arsitektur, HTTPS, dan rate limiting terdistribusi sebelum deployment publik.
