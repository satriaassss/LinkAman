"""
linkaman_features.py
====================
Modul ekstraksi fitur URL untuk proyek LinkAman.

Modul yang SAMA dipakai oleh:
  - Notebook 02 (membuat dataset fitur),
  - Notebook 03/04 (cek konsistensi),
  - aplikasi Flask (inferensi),
sehingga urutan fitur dan cara perhitungannya identik antara training dan inferensi.

Semua fitur dihitung HANYA dari teks URL (tanpa membuka halaman website).
"""
import ipaddress
import re
from urllib.parse import urlsplit

import tldextract

# Public Suffix List bawaan paket tldextract (snapshot) dipakai secara offline,
# sehingga hasil parsing deterministik dan sama di Colab maupun server Flask.
_EXTRACTOR = tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None)

# ---------------------------------------------------------------------------
# Konfigurasi fitur
# ---------------------------------------------------------------------------
SUSPICIOUS_KEYWORDS = (
    "login", "signin", "sign-in", "verify", "verification", "account", "update",
    "secure", "security", "banking", "confirm", "password", "passwd", "paypal",
    "ebay", "webscr", "wallet", "suspend", "suspended", "unlock", "invoice",
    "billing", "credential",
)

URL_SHORTENERS = frozenset({
    "bit.ly", "tinyurl.com", "goo.gl", "t.co", "ow.ly", "is.gd", "buff.ly",
    "rebrand.ly", "cutt.ly", "shorturl.at", "tiny.cc", "bit.do", "t.ly",
    "rb.gy", "s.id", "v.gd", "lnkd.in", "adf.ly", "shorte.st", "soo.gd",
})

# Karakter khusus (selain titik, hubung, garis miring, underscore yang dihitung terpisah)
SPECIAL_CHARS = frozenset("?=&%@#$!~+*,;")

ALL_FEATURE_COLUMNS = [
    "url_length",
    "hostname_length",
    "domain_length",
    "path_length",
    "query_length",
    "dot_count",
    "hyphen_count",
    "slash_count",
    "digit_count",
    "special_char_count",
    "subdomain_count",
    "has_ip_address",
    "has_https",
    "has_at_symbol",
    "has_suspicious_keyword",
    "has_url_shortener",
    "domain_has_digit",
    "underscore_count",
    "percent_encoding_count",
    "path_depth",
]

# Fitur level-host: dihitung HANYA dari skema + host (path/query/fragment diabaikan).
# Alasan: pada PhiUSIIL, URL legitimate hampir selalu tanpa path, sehingga fitur berbasis path
# (path_length, slash_count, dst.) menjadi "jalan pintas" (shortcut) dan bukan sinyal phishing nyata.
PATH_DEPENDENT_FEATURES = ("path_length", "query_length", "slash_count", "path_depth", "percent_encoding_count")
HOST_FEATURE_COLUMNS = [c for c in ALL_FEATURE_COLUMNS if c not in PATH_DEPENDENT_FEATURES]

FEATURE_SETS = {"full": ALL_FEATURE_COLUMNS, "host": HOST_FEATURE_COLUMNS}

# Set fitur aktif secara default. Salinan modul di folder flask_bundle menimpa nilai ini
# (oleh Notebook 04) sesuai model yang disimpan, sehingga aplikasi Flask tidak perlu diubah.
ACTIVE_FEATURE_SET = "host"
FEATURE_COLUMNS = FEATURE_SETS[ACTIVE_FEATURE_SET]

_PCT_RE = re.compile(r"%[0-9a-fA-F]{2}")
_IP_PART_RE = re.compile(r"^(0x[0-9a-fA-F]+|\d+)$")           # bagian IP: desimal atau heksadesimal
_WS_RE = re.compile(r"\s")


def _ensure_scheme(url: str) -> str:
    """Tambahkan skema sementara agar urlsplit mengenali hostname."""
    url = url.strip()
    if "://" not in url:
        return "http://" + url
    return url


def normalize_url(url) -> str:
    """Normalisasi ringan untuk deteksi duplikat: strip spasi, skema+host huruf kecil,
    hapus garis miring penutup. Path/query dipertahankan apa adanya (case-sensitive)."""
    if not isinstance(url, str):
        return ""
    url = url.strip()
    try:
        parts = urlsplit(_ensure_scheme(url))
        scheme = parts.scheme.lower()
        netloc = parts.netloc.lower()
        rest = parts.path + (("?" + parts.query) if parts.query else "")
        if parts.fragment:
            rest += "#" + parts.fragment
        rest = rest.rstrip("/") if rest.strip("/") else ""
        return f"{scheme}://{netloc}{rest}"
    except ValueError:
        return url


def is_valid_url(url) -> bool:
    """Validasi sederhana: string tak kosong, tanpa spasi, skema http/https,
    hostname tidak kosong, panjang wajar (<= 2048 karakter)."""
    if not isinstance(url, str):
        return False
    url = url.strip()
    if not url or len(url) > 2048 or _WS_RE.search(url):
        return False
    try:
        parts = urlsplit(url)
        if parts.scheme.lower() not in ("http", "https"):
            return False
        host = parts.hostname
        return bool(host)
    except ValueError:
        return False


def _is_ip_host(host: str) -> bool:
    if not host:
        return False
    try:
        ipaddress.ip_address(host.strip("[]"))
        return True
    except ValueError:
        pass
    # Bentuk IP "tersamar": 0x7f.0.0.1, 010.0.0.1, 3232235777 (desimal tunggal), 0xC0A80001
    parts = host.split(".")
    if not all(_IP_PART_RE.match(x) for x in parts):
        return False
    if len(parts) == 4:
        return True
    return len(parts) == 1 and (host.lower().startswith("0x") or len(host) >= 8)


def parse_url(url: str) -> dict:
    """Pecah URL menjadi komponen: scheme, hostname, subdomain, domain utama
    (registered domain), suffix, path, query. Mengembalikan dict."""
    raw = url.strip()
    parts = urlsplit(_ensure_scheme(raw))
    hostname = (parts.hostname or "").lower()
    is_ip = _is_ip_host(hostname)
    if is_ip:
        subdomain, domain_name, suffix, registered = "", hostname, "", hostname
    else:
        ext = _EXTRACTOR(hostname)
        subdomain, domain_name, suffix = ext.subdomain, ext.domain, ext.suffix
        registered = ".".join(p for p in (ext.domain, ext.suffix) if p)
        if not registered:           # mis. 'localhost' / host tanpa suffix valid
            registered = hostname
    return {
        "scheme": parts.scheme.lower(),
        "hostname": hostname,
        "is_ip": is_ip,
        "subdomain": subdomain,
        "domain_name": domain_name,
        "suffix": suffix,
        "registered_domain": registered,
        "path": parts.path,
        "query": parts.query,
    }


def get_registered_domain(url: str) -> str:
    """Domain utama (mis. 'example.co.id') - dipakai sebagai grup pada split berbasis domain."""
    try:
        return parse_url(url)["registered_domain"]
    except ValueError:
        return ""


def canonicalize_for_features(url: str, scope: str) -> str:
    """Bentuk kanonik URL sebelum fitur dihitung.
    - scope 'host': hanya skema + netloc (path, query, fragment dibuang).
    - scope 'full': garis miring penutup pada URL tanpa path/query/fragment dibuang,
      sehingga 'https://a.com/' dan 'https://a.com' menghasilkan fitur identik."""
    raw = url.strip()
    parts = urlsplit(_ensure_scheme(raw))
    if scope == "host":
        return f"{parts.scheme.lower()}://{parts.netloc}"
    if parts.path == "/" and not parts.query and not parts.fragment and raw.endswith("/"):
        return raw[:-1]
    return raw


def extract_features(url: str, scope=None) -> dict:
    """Ekstraksi fitur numerik dari satu URL. scope: 'full' (20 fitur) atau 'host' (15 fitur);
    None = ACTIVE_FEATURE_SET. Urutan kunci = FEATURE_SETS[scope]."""
    scope = scope or ACTIVE_FEATURE_SET
    if scope not in FEATURE_SETS:
        raise ValueError(f"scope tidak dikenal: {scope}")
    raw = canonicalize_for_features(url, scope)
    p = parse_url(raw)
    low = raw.lower()

    sub_labels = [l for l in p["subdomain"].split(".") if l and l != "www"]
    path_segments = [s for s in p["path"].split("/") if s]

    feats = {
        "url_length": len(raw),
        "hostname_length": len(p["hostname"]),
        "domain_length": len(p["registered_domain"]),
        "path_length": len(p["path"]),
        "query_length": len(p["query"]),
        "dot_count": raw.count("."),
        "hyphen_count": raw.count("-"),
        "slash_count": raw.count("/"),
        "digit_count": sum(c.isdigit() for c in raw),
        "special_char_count": sum(c in SPECIAL_CHARS for c in raw),
        "subdomain_count": 0 if p["is_ip"] else len(sub_labels),
        "has_ip_address": int(p["is_ip"]),
        "has_https": int(p["scheme"] == "https"),
        "has_at_symbol": int("@" in raw),
        "has_suspicious_keyword": int(any(k in low for k in SUSPICIOUS_KEYWORDS)),
        "has_url_shortener": int(p["registered_domain"] in URL_SHORTENERS),
        "domain_has_digit": int(any(c.isdigit() for c in p["domain_name"] or p["hostname"])),
        "underscore_count": raw.count("_"),
        "percent_encoding_count": len(_PCT_RE.findall(raw)),
        "path_depth": len(path_segments),
    }
    return {k: feats[k] for k in FEATURE_SETS[scope]}


def extract_features_batch(urls, scope=None):
    """Ekstraksi fitur untuk iterable URL -> pandas.DataFrame (kolom = FEATURE_SETS[scope])."""
    import pandas as pd
    scope = scope or ACTIVE_FEATURE_SET
    rows = [extract_features(u, scope) for u in urls]
    return pd.DataFrame(rows, columns=FEATURE_SETS[scope])
