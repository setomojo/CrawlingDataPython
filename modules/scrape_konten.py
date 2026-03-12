"""
MODUL 3: SCRAPING KONTEN WEB
==============================
Scraping adalah proses mengekstrak data spesifik dari
halaman web secara otomatis. Modul ini mendemonstrasikan:
  - Scraping tabel data
  - Scraping daftar artikel/berita
  - Scraping dengan filter dan kondisi
  - Teknik menghindari blocking (delay, user-agent)

Data target: situs latihan yang aman & legal untuk scraping
"""

import requests
import time
import re
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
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


def fetch(url: str) -> BeautifulSoup | None:
    try:
        resp = requests.get(url, headers=HEADERS, timeout=12)
        resp.raise_for_status()
        return BeautifulSoup(resp.text, "lxml")
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return None


# ─── Demo 1: Scraping Daftar Buku ────────────────────────────
def scrape_buku():
    separator("SCRAPING DAFTAR BUKU – books.toscrape.com")
    BASE = "https://books.toscrape.com/catalogue/"

    print("\n  Pilih filter:")
    print("    [1] Semua buku (halaman 1)")
    print("    [2] Filter berdasarkan rating bintang")
    print("    [3] Filter berdasarkan harga maksimum")
    print("  Pilihan: ", end="")
    f = input().strip()

    url = "https://books.toscrape.com/"
    print(f"\n  🕸  Crawling {url} ...\n")
    soup = fetch(url)
    if not soup:
        return

    rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    emoji_map  = {1: "⭐", 2: "⭐⭐", 3: "⭐⭐⭐", 4: "⭐⭐⭐⭐", 5: "⭐⭐⭐⭐⭐"}

    buku_raw = soup.select("article.product_pod")
    buku_data = []
    for b in buku_raw:
        judul  = b.find("h3").find("a").get("title", "?")
        harga_str = b.find("p", class_="price_color").text.strip()
        harga  = float(re.sub(r"[^0-9.]", "", harga_str))
        r_cls  = b.find("p", class_="star-rating")
        rating = rating_map.get(r_cls["class"][1], 0) if r_cls else 0
        link   = BASE + b.find("h3").find("a").get("href", "")
        buku_data.append({"judul": judul, "harga": harga, "rating": rating, "link": link})

    # Filter
    if f == "2":
        min_r = 0
        while True:
            print("  Minimal rating (1–5): ", end="")
            try:
                min_r = int(input().strip())
                if 1 <= min_r <= 5:
                    break
            except ValueError:
                pass
            print("  [!] Masukkan 1–5")
        buku_data = [b for b in buku_data if b["rating"] >= min_r]
        print(f"\n  Buku dengan rating ≥ {min_r} bintang: {len(buku_data)} buku\n")
    elif f == "3":
        max_h = 0.0
        while True:
            print("  Harga maksimum (£): ", end="")
            try:
                max_h = float(input().strip())
                break
            except ValueError:
                print("  [!] Masukkan angka")
        buku_data = [b for b in buku_data if b["harga"] <= max_h]
        print(f"\n  Buku dengan harga ≤ £{max_h:.2f}: {len(buku_data)} buku\n")

    if not buku_data:
        print("  Tidak ada buku yang memenuhi filter.")
        return

    print(f"  {'No':<4} {'Judul':<42} {'Harga':>8}  {'Rating'}")
    print(f"  {'─'*4} {'─'*42} {'─'*8}  {'─'*12}")
    for i, b in enumerate(buku_data[:15], 1):
        j = b["judul"][:40] + ".." if len(b["judul"]) > 40 else b["judul"]
        rating_str = emoji_map.get(b["rating"], str(b["rating"]))
        print(f"  {i:<4} {j:<42} £{b['harga']:>6.2f}  {rating_str}")

    # Statistik
    separator("Statistik")
    harga_list = [b["harga"] for b in buku_data]
    print(f"\n  Total buku   : {len(buku_data)}")
    print(f"  Harga rata² : £{sum(harga_list)/len(harga_list):.2f}")
    print(f"  Termurah     : £{min(harga_list):.2f}")
    print(f"  Termahal     : £{max(harga_list):.2f}")


# ─── Demo 2: Scraping Quotes ─────────────────────────────────
def scrape_quotes():
    separator("SCRAPING KUTIPAN – quotes.toscrape.com")
    url = "https://quotes.toscrape.com/"
    print(f"\n  🕸  Crawling {url} ...\n")

    soup = fetch(url)
    if not soup:
        return

    quotes = soup.select("div.quote")
    print(f"  Ditemukan {len(quotes)} kutipan\n")
    separator("10 Kutipan Teratas")

    for i, q in enumerate(quotes[:10], 1):
        teks   = q.select_one("span.text").text.strip()
        penulis = q.select_one("small.author").text.strip()
        tags   = [t.text for t in q.select("a.tag")]

        teks_singkat = teks[:80] + "..." if len(teks) > 80 else teks
        print(f"\n  [{i}] {teks_singkat}")
        print(f"       — {penulis}")
        print(f"       🏷  {', '.join(tags)}")

    # Top penulis
    separator("Statistik Penulis")
    penulis_count: dict[str, int] = {}
    for q in quotes:
        p = q.select_one("small.author").text.strip()
        penulis_count[p] = penulis_count.get(p, 0) + 1

    sorted_penulis = sorted(penulis_count.items(), key=lambda x: x[1], reverse=True)
    print()
    for nama, cnt in sorted_penulis:
        bar = "█" * cnt + "░" * (5 - cnt)
        print(f"  {nama:<25} [{bar}] {cnt} kutipan")


# ─── Demo 3: Scraping Wikipedia ──────────────────────────────
def scrape_wikipedia():
    separator("SCRAPING DATA DARI WIKIPEDIA")
    print("\n  Masukkan topik Wikipedia (bahasa Indonesia):")
    print("  contoh: Python_(bahasa_pemrograman), Kecerdasan_buatan, Jakarta")
    print("  Topik: ", end="")
    topik = input().strip().replace(" ", "_")
    if not topik:
        topik = "Python_(bahasa_pemrograman)"

    url = f"https://id.wikipedia.org/wiki/{topik}"
    print(f"\n  🕸  Crawling {url} ...\n")
    soup = fetch(url)
    if not soup:
        return

    # Judul
    judul = soup.find("h1", id="firstHeading")
    if not judul:
        print("  [!] Halaman tidak ditemukan.")
        return
    print(f"  📖 Judul   : {judul.text.strip()}")

    # Deskripsi singkat (paragraf pertama yang cukup panjang)
    konten = soup.find("div", class_="mw-parser-output")
    if konten:
        for p in konten.find_all("p", recursive=False):
            teks = p.get_text().strip()
            if len(teks) > 80:
                print(f"\n  📝 Ringkasan:\n")
                # Bersihkan referensi [1][2] dst
                teks_bersih = re.sub(r"\[\d+\]", "", teks)
                kata = teks_bersih.split()
                baris = ""
                for w in kata[:80]:  # Maksimal 80 kata
                    if len(baris) + len(w) > 70:
                        print(f"  {baris}")
                        baris = w + " "
                    else:
                        baris += w + " "
                if baris:
                    print(f"  {baris}")
                print("  ...")
                break

    # Daftar judul section
    separator("Daftar Bagian (Sections)")
    sections = soup.select("h2 .mw-headline, h3 .mw-headline")
    print()
    for i, s in enumerate(sections[:12], 1):
        print(f"  {i:>2}. {s.text.strip()}")

    # Tabel pertama jika ada
    tabel = soup.find("table", class_="wikitable")
    if tabel:
        separator("Tabel Pertama (5 baris)")
        rows = tabel.find_all("tr")
        print()
        for row in rows[:6]:
            cells = [td.get_text(strip=True)[:20] for td in row.find_all(["th", "td"])]
            if cells:
                print("  │ " + " │ ".join(f"{c:<20}" for c in cells[:4]) + " │")


def jalankan_scrape_konten():
    print("  ════════════════════════════════════════════════════")
    print("   MODUL 3: SCRAPING KONTEN WEB")
    print("  ════════════════════════════════════════════════════")
    print("""
  Scraping adalah proses ekstraksi data terstruktur
  dari halaman web. Selalu pastikan scraping dilakukan
  pada situs yang mengizinkannya (cek robots.txt).

  Situs target modul ini (legal untuk scraping latihan):
    • books.toscrape.com  – katalog buku
    • quotes.toscrape.com – kutipan terkenal
    • id.wikipedia.org    – ensiklopedia
""")
    print("  Pilih demo:")
    print("    [1] Scrape Daftar Buku (books.toscrape.com)")
    print("    [2] Scrape Kutipan (quotes.toscrape.com)")
    print("    [3] Scrape Wikipedia")
    print("  Pilihan: ", end="")
    p = input().strip()

    demo_map = {
        "1": scrape_buku,
        "2": scrape_quotes,
        "3": scrape_wikipedia,
    }
    if p in demo_map:
        demo_map[p]()
    else:
        print("  [!] Pilihan tidak valid.")

    input("\n  [Tekan Enter untuk kembali ke menu...]")
