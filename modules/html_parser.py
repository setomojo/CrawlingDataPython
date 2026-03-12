"""
MODUL 2: HTML PARSING (BeautifulSoup)
======================================
BeautifulSoup adalah library Python untuk parsing (mengurai)
dokumen HTML dan XML. Setelah mendapatkan halaman web via
requests, BeautifulSoup memudahkan kita:
  - Menavigasi struktur DOM
  - Menemukan elemen berdasarkan tag, class, id, atribut
  - Mengekstrak teks, link, atribut elemen

Metode pencarian:
  find()        → Cari 1 elemen pertama
  find_all()    → Cari semua elemen yang cocok
  select()      → Cari dengan CSS selector
  select_one()  → Cari 1 elemen dengan CSS selector
"""

import requests
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
    )
}


def separator(title=""):
    lebar = 56
    if title:
        sisa = lebar - len(title) - 2
        kiri = sisa // 2
        kanan = sisa - kiri
        print(f"\n  {'─'*kiri} {title} {'─'*kanan}")
    else:
        print(f"  {'─'*lebar}")


def fetch_soup(url: str) -> BeautifulSoup | None:
    """Ambil halaman dan kembalikan objek BeautifulSoup."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        return BeautifulSoup(resp.text, "lxml")
    except Exception as e:
        print(f"  ❌ Gagal mengambil halaman: {e}")
        return None


def demo_struktur_html():
    """Demo parsing struktur dasar HTML dari string."""
    separator("PARSING STRUKTUR HTML (dari string)")

    html_contoh = """
    <!DOCTYPE html>
    <html lang='id'>
    <head>
        <title>Halaman Contoh Crawling</title>
        <meta charset='UTF-8'>
    </head>
    <body>
        <header>
            <h1 id='judul-utama'>Selamat Datang di Web Crawling</h1>
            <nav>
                <a href='/home'>Beranda</a>
                <a href='/about'>Tentang</a>
                <a href='/contact'>Kontak</a>
            </nav>
        </header>
        <main>
            <article class='berita' data-id='1'>
                <h2>Artikel Pertama</h2>
                <p class='isi'>Ini adalah paragraf pertama yang berisi informasi penting.</p>
                <span class='tag'>Python</span>
                <span class='tag'>Crawling</span>
            </article>
            <article class='berita' data-id='2'>
                <h2>Artikel Kedua</h2>
                <p class='isi'>Paragraf kedua dengan konten berbeda.</p>
                <span class='tag'>Data Science</span>
            </article>
        </main>
        <ul id='daftar-buah'>
            <li>Apel</li>
            <li>Mangga</li>
            <li>Jeruk</li>
        </ul>
    </body>
    </html>
    """

    soup = BeautifulSoup(html_contoh, "lxml")

    separator("find() – Cari Elemen Pertama")
    judul = soup.find("h1")
    print(f"\n  find('h1')          : {judul.text.strip()}")

    judul_id = soup.find(id="judul-utama")
    print(f"  find(id='judul...'): {judul_id.text.strip()}")

    p_pertama = soup.find("p", class_="isi")
    print(f"  find('p', class_)  : {p_pertama.text.strip()[:50]}...")

    separator("find_all() – Cari Semua Elemen")
    semua_h2 = soup.find_all("h2")
    print(f"\n  Jumlah <h2>  : {len(semua_h2)}")
    for h in semua_h2:
        print(f"    → {h.text.strip()}")

    semua_link = soup.find_all("a")
    print(f"\n  Jumlah <a>   : {len(semua_link)}")
    for a in semua_link:
        print(f"    → href='{a.get('href')}' | teks='{a.text}'")

    semua_tag = soup.find_all("span", class_="tag")
    print(f"\n  Tags ditemukan: {[t.text for t in semua_tag]}")

    separator("CSS Selector – select() & select_one()")
    print()
    # select_one
    artikel1 = soup.select_one("article[data-id='1'] h2")
    print(f"  select_one('article[data-id=1] h2') : {artikel1.text}")

    # select semua artikel
    semua_artikel = soup.select("article.berita")
    print(f"  select('article.berita') count       : {len(semua_artikel)}")

    # Item list
    buah = soup.select("#daftar-buah li")
    print(f"  select('#daftar-buah li')            : {[b.text for b in buah]}")

    separator("Navigasi DOM (parent, children, siblings)")
    artikel = soup.find("article")
    print(f"\n  Elemen pertama   : <{artikel.name}>")
    print(f"  Parent-nya       : <{artikel.parent.name}>")
    print(f"  Children (nama)  : {[c.name for c in artikel.children if c.name]}")
    h2 = artikel.find("h2")
    print(f"  next_sibling <h2>: {h2.find_next_sibling().text.strip()[:40]}")


def demo_parsing_web():
    """Demo parsing halaman web nyata."""
    separator("PARSING HALAMAN WEB NYATA")

    # Gunakan example.com yang sederhana dan stabil
    url = "https://books.toscrape.com/"
    print(f"\n  Target: {url}")
    print("  (Situs latihan scraping: books.toscrape.com)\n")

    soup = fetch_soup(url)
    if not soup:
        return

    # Judul halaman
    title = soup.find("title")
    print(f"  Judul halaman : {title.text.strip() if title else '-'}")

    # Ambil buku-buku
    buku_list = soup.select("article.product_pod")
    print(f"  Buku ditemukan: {len(buku_list)} buku di halaman pertama\n")

    separator("10 Buku Pertama")
    print(f"\n  {'No':<4} {'Judul':<45} {'Rating':<10} {'Harga'}")
    print(f"  {'─'*4} {'─'*45} {'─'*10} {'─'*10}")

    rating_map = {"One": "⭐", "Two": "⭐⭐", "Three": "⭐⭐⭐",
                  "Four": "⭐⭐⭐⭐", "Five": "⭐⭐⭐⭐⭐"}

    for i, buku in enumerate(buku_list[:10], 1):
        judul = buku.find("h3").find("a").get("title", "Unknown")
        harga = buku.find("p", class_="price_color").text.strip()
        rating_cls = buku.find("p", class_="star-rating")
        rating_word = rating_cls["class"][1] if rating_cls else "?"
        rating = rating_map.get(rating_word, rating_word)

        judul_singkat = judul[:43] + ".." if len(judul) > 43 else judul
        print(f"  {i:<4} {judul_singkat:<45} {rating:<12} {harga}")


def demo_atribut():
    """Demo ekstraksi atribut elemen."""
    separator("EKSTRAKSI ATRIBUT ELEMEN")
    url = "https://books.toscrape.com/"
    print(f"\n  Mengambil atribut dari: {url}\n")

    soup = fetch_soup(url)
    if not soup:
        return

    # Semua gambar
    gambar = soup.find_all("img")
    print(f"  Total <img> ditemukan: {len(gambar)}\n")
    print(f"  {'No':<4} {'src (singkat)':<45} {'alt'}")
    print(f"  {'─'*4} {'─'*45} {'─'*20}")
    for i, img in enumerate(gambar[:8], 1):
        src = img.get("src", "-")
        alt = img.get("alt", "-")
        src_s = ("..." + src[-42:]) if len(src) > 45 else src
        print(f"  {i:<4} {src_s:<45} {alt[:20]}")

    # Meta tags
    separator("Meta Tags")
    meta_tags = soup.find_all("meta")
    print()
    for m in meta_tags:
        name = m.get("name") or m.get("property") or m.get("charset") or "-"
        content = m.get("content", "")
        print(f"  {name:<20}: {content[:60]}")


def jalankan_html_parser():
    print("  ════════════════════════════════════════════════════")
    print("   MODUL 2: HTML PARSING (BeautifulSoup)")
    print("  ════════════════════════════════════════════════════")
    print("""
  BeautifulSoup mengurai HTML menjadi pohon elemen
  yang dapat ditelusuri dengan mudah.

  Metode utama:
    find()       → 1 elemen pertama
    find_all()   → semua elemen yang cocok
    select()     → CSS selector
""")
    print("  Pilih demo:")
    print("    [1] Parsing Struktur HTML (dari string)")
    print("    [2] Parsing Halaman Web Nyata (books.toscrape.com)")
    print("    [3] Ekstraksi Atribut (<img>, <meta>, <a>)")
    print("  Pilihan: ", end="")
    p = input().strip()

    demo_map = {
        "1": demo_struktur_html,
        "2": demo_parsing_web,
        "3": demo_atribut,
    }
    if p in demo_map:
        demo_map[p]()
    else:
        print("  [!] Pilihan tidak valid.")

    input("\n  [Tekan Enter untuk kembali ke menu...]")
