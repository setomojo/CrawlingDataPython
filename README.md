# 🕸️ Praktikum Crawling Data Sederhana

Aplikasi **command-line interaktif** berbasis Python yang mencakup seluruh materi perkuliahan **Crawling Data Sederhana**. Dibangun menggunakan `requests` dan `BeautifulSoup`, tanpa framework berat.

---

## 📚 Materi yang Dicakup

| Modul | Topik | Konsep Utama |
|-------|-------|--------------|
| 1 | **HTTP Request & Response** | GET, POST, Status Code, Headers |
| 2 | **HTML Parsing** | BeautifulSoup, `find()`, `select()`, navigasi DOM |
| 3 | **Scraping Konten Web** | Buku, Kutipan, Wikipedia — filter & statistik |
| 4 | **Export Data** | CSV, JSON, TXT — progress bar, analisis data |
| 5 | **Multi-page Crawling** | Pagination, rate limiting, etika crawling |

---

## 🗂️ Struktur Proyek

```
CrawlingDataPython/
├── main.py                    # Menu utama & entry point
├── requirements.txt           # Dependensi Python
├── README.md
├── modules/
│   ├── __init__.py
│   ├── http_request.py        # Modul 1: HTTP Request & Response
│   ├── html_parser.py         # Modul 2: HTML Parsing
│   ├── scrape_konten.py       # Modul 3: Scraping Konten
│   ├── export_data.py         # Modul 4: Export CSV & JSON
│   └── multi_page.py          # Modul 5: Multi-page Crawling
└── output/                    # (digenerate saat runtime)
    ├── buku_YYYYMMDD.csv
    ├── buku_YYYYMMDD.json
    └── laporan_YYYYMMDD.txt
```

---

## ⚙️ Cara Menjalankan

### 1. Install Dependensi
```bash
pip install -r requirements.txt
```

### 2. Jalankan Aplikasi
```bash
python3 main.py
```

---

## 🚀 Fitur per Modul

### Modul 1 – HTTP Request & Response
Menggunakan `httpbin.org` sebagai target pengujian yang aman:
- **GET Request** — analisis status code, latency, headers
- **Status Code** — demo semua kode umum (200, 404, 500, dll.)
- **Headers** — kirim custom headers, lihat apa yang diterima server
- **POST Request** — kirim form data & lihat response

```
  Status Code  : 200 OK     ✅ Sukses (2xx)
  Latency      : 342.1 ms
  Content-Type : application/json
  IP Klien     : 180.254.xxx.xxx
```

### Modul 2 – HTML Parsing (BeautifulSoup)
- **Parsing String HTML** — demo `find()`, `find_all()`, CSS selector, navigasi DOM
- **Parsing Web Nyata** — scrape `books.toscrape.com` tampilkan tabel buku
- **Ekstraksi Atribut** — ambil semua `<img>`, `<meta>`, `<a>` dari halaman

```python
soup.find("h1")                          # 1 elemen
soup.find_all("p", class_="isi")         # semua elemen
soup.select("article[data-id='1'] h2")   # CSS selector
soup.select_one("#daftar-buah li")       # CSS selector 1
```

### Modul 3 – Scraping Konten Web
Situs target yang **legal dan aman** untuk latihan:

| Situs | Konten |
|-------|--------|
| `books.toscrape.com` | Katalog buku dengan harga & rating |
| `quotes.toscrape.com` | Kutipan terkenal dari berbagai tokoh |
| `id.wikipedia.org` | Artikel ensiklopedia (topik pilihan) |

### Modul 4 – Export Data
Crawl buku lalu simpan ke 3 format sekaligus:
```
  ✅ CSV  → output/buku_20240312_094500.csv
  ✅ JSON → output/buku_20240312_094500.json
  ✅ TXT  → output/laporan_20240312_094500.txt
```
Dilengkapi **progress bar** saat crawling dan **analisis statistik** dari file.

### Modul 5 – Multi-page Crawling
- **Pagination otomatis** — deteksi tombol "Next", ikuti link ke halaman berikutnya
- **Rate limiting** — delay 0.8 detik antar request (etika crawling)
- **robots.txt checker** — cek apakah situs mengizinkan crawling
- **Progress tracking** — progress bar per halaman + statistik akhir

```
  [████████████████░░░░░░░░░]  65.0% (13/20) Hal 13 | 20 buku | 412ms
```

---

## 🧰 Library yang Digunakan

| Library | Fungsi |
|---------|--------|
| `requests` | HTTP request (GET, POST, HEAD) |
| `beautifulsoup4` | Parsing & navigasi HTML/XML |
| `lxml` | Parser HTML yang cepat |
| `csv`, `json` | Export data (built-in Python) |
| `re`, `time`, `os` | Utilitas (built-in Python) |

---

## ⚠️ Etika Crawling

> Selalu patuhi aturan ini sebelum melakukan crawling:

1. **Cek `robots.txt`** — `https://situs.com/robots.txt`
2. **Tambahkan delay** antar request (min. 0.5–1 detik)
3. **Gunakan User-Agent** yang jelas dan jujur
4. **Patuhi Terms of Service** situs target
5. **Jangan crawl data pribadi** tanpa izin
6. **Batasi jumlah request** agar tidak memberatkan server

---

## 👨‍💻 Teknologi

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![requests](https://img.shields.io/badge/requests-2.x-orange)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-4.x-green)
![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey)

---

> Dibuat untuk keperluan praktikum mata kuliah **Crawling Data Sederhana**.
