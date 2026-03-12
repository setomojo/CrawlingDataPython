"""
MODUL 1: HTTP REQUEST & RESPONSE
=================================
HTTP (HyperText Transfer Protocol) adalah dasar komunikasi web.
Dalam crawling data, kita perlu memahami:
  - Method: GET, POST, HEAD
  - Status Code: 200 OK, 404 Not Found, 403 Forbidden, dll.
  - Headers: User-Agent, Content-Type, dll.
  - Response: content, text, status_code, headers

Library: requests (https://docs.python-requests.org)
"""

import requests
import json
import time


def separator(title=""):
    lebar = 56
    if title:
        sisa = lebar - len(title) - 2
        kiri = sisa // 2
        kanan = sisa - kiri
        print(f"\n  {'─'*kiri} {title} {'─'*kanan}")
    else:
        print(f"  {'─'*lebar}")


# User-Agent agar tidak diblokir server
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


def demo_get_request():
    """Demo HTTP GET request dengan analisis response."""
    separator("HTTP GET REQUEST")
    url = "https://httpbin.org/get"
    print(f"\n  Target URL : {url}")
    print(f"  Method     : GET")
    print(f"  Mengirim request...\n")

    try:
        t_mulai = time.time()
        resp = requests.get(url, headers=HEADERS, timeout=10)
        t_selesai = time.time()
        latency = (t_selesai - t_mulai) * 1000

        separator("Response Info")
        print(f"\n  Status Code  : {resp.status_code} {resp.reason}")
        print(f"  Latency      : {latency:.1f} ms")
        print(f"  Content-Type : {resp.headers.get('Content-Type', '-')}")
        print(f"  Size         : {len(resp.content)} bytes")

        # Interpretasi status code
        kode = resp.status_code
        if 200 <= kode < 300:
            print(f"  Status       : ✅ Sukses (2xx)")
        elif 300 <= kode < 400:
            print(f"  Status       : 🔄 Redirect (3xx)")
        elif 400 <= kode < 500:
            print(f"  Status       : ❌ Client Error (4xx)")
        elif 500 <= kode < 600:
            print(f"  Status       : 💥 Server Error (5xx)")

        separator("Response Headers (sebagian)")
        for k in ["Server", "Date", "Content-Type", "X-Processed-Time"]:
            if k in resp.headers:
                print(f"  {k:<22}: {resp.headers[k]}")

        separator("Response Body (JSON)")
        data = resp.json()
        print(f"\n  IP Klien    : {data.get('origin', '-')}")
        print(f"  URL         : {data.get('url', '-')}")
        print(f"  User-Agent  : {list(data.get('headers', {}).values())[0] if data.get('headers') else '-'}")

    except requests.exceptions.ConnectionError:
        print("  ❌ Gagal terhubung. Cek koneksi internet.")
    except requests.exceptions.Timeout:
        print("  ❌ Request timeout (> 10 detik).")
    except Exception as e:
        print(f"  ❌ Error: {e}")


def demo_status_codes():
    """Demo berbagai HTTP status code."""
    separator("BERBAGAI HTTP STATUS CODE")
    kode_list = [200, 201, 301, 400, 404, 500]
    print()
    for kode in kode_list:
        url = f"https://httpbin.org/status/{kode}"
        try:
            resp = requests.get(url, headers=HEADERS, timeout=8, allow_redirects=False)
            ikon = "✅" if 200 <= resp.status_code < 300 else \
                   "🔄" if 300 <= resp.status_code < 400 else \
                   "❌" if 400 <= resp.status_code < 500 else "💥"
            print(f"  {ikon} {kode} → {resp.status_code} {resp.reason}")
        except Exception as e:
            print(f"  ⚠️  {kode} → Error: {e}")
        time.sleep(0.3)

    separator("Referensi Status Code")
    status_info = {
        "200 OK":                  "Request berhasil",
        "201 Created":             "Resource baru berhasil dibuat",
        "301 Moved Permanently":   "URL sudah dipindah permanen",
        "400 Bad Request":         "Request tidak valid",
        "403 Forbidden":           "Akses ditolak (perlu login/izin)",
        "404 Not Found":           "Halaman tidak ditemukan",
        "429 Too Many Requests":   "Rate limit terlampaui",
        "500 Internal Server Error": "Kesalahan di sisi server",
        "503 Service Unavailable": "Server sedang down/maintenance",
    }
    print()
    for kode, desc in status_info.items():
        print(f"  {kode:<35} {desc}")


def demo_headers():
    """Demo analisis request & response headers."""
    separator("ANALISIS HEADERS")
    url = "https://httpbin.org/headers"

    custom_headers = {
        **HEADERS,
        "Accept":          "text/html,application/json",
        "Accept-Language": "id-ID,id;q=0.9,en;q=0.8",
        "X-Custom-Header": "PraktikumCrawling2024",
    }

    print(f"\n  Mengirim request dengan custom headers ke:\n  {url}\n")
    try:
        resp = requests.get(url, headers=custom_headers, timeout=10)
        data = resp.json()
        separator("Headers yang Diterima Server")
        print()
        for k, v in sorted(data.get("headers", {}).items()):
            print(f"  {k:<30}: {v[:60]}{'...' if len(v)>60 else ''}")
    except Exception as e:
        print(f"  ❌ Error: {e}")


def demo_post_request():
    """Demo HTTP POST dengan form data."""
    separator("HTTP POST REQUEST")
    url = "https://httpbin.org/post"

    payload = {
        "nama":   "Mahasiswa Crawling",
        "nim":    "12345678",
        "prodi":  "Teknik Informatika",
        "tugas":  "Praktikum Crawling Data",
    }

    print(f"\n  URL    : {url}")
    print(f"  Method : POST")
    print(f"  Data   : {json.dumps(payload, indent=4).replace(chr(10), chr(10)+'  ')}\n")

    try:
        resp = requests.post(url, data=payload, headers=HEADERS, timeout=10)
        data = resp.json()
        separator("Server Menerima Form Data")
        print()
        for k, v in data.get("form", {}).items():
            print(f"  {k:<12}: {v}")
        print(f"\n  Status : {resp.status_code} {resp.reason} ✅")
    except Exception as e:
        print(f"  ❌ Error: {e}")


def jalankan_http_request():
    print("  ════════════════════════════════════════════════════")
    print("   MODUL 1: HTTP REQUEST & RESPONSE")
    print("  ════════════════════════════════════════════════════")
    print("""
  HTTP adalah protokol dasar untuk crawling data.
  Kita menggunakan library 'requests' untuk:
    GET  → Mengambil data dari server
    POST → Mengirim data ke server
    HEAD → Mengambil header tanpa body
""")
    print("  Pilih demo:")
    print("    [1] HTTP GET Request & analisis response")
    print("    [2] Demo berbagai Status Code")
    print("    [3] Analisis Request & Response Headers")
    print("    [4] HTTP POST Request")
    print("  Pilihan: ", end="")
    p = input().strip()

    demo_map = {
        "1": demo_get_request,
        "2": demo_status_codes,
        "3": demo_headers,
        "4": demo_post_request,
    }
    if p in demo_map:
        demo_map[p]()
    else:
        print("  [!] Pilihan tidak valid.")

    input("\n  [Tekan Enter untuk kembali ke menu...]")
