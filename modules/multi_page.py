"""
MODUL 5: MULTI-PAGE & PAGINATION CRAWLING
==========================================
Di dunia nyata, data tersebar di banyak halaman.
Modul ini mengajarkan teknik:
  - Crawling multi-halaman dengan loop
  - Deteksi & navigasi tombol "Next Page"
  - Crawling dengan batas halaman (limit)
  - Rate limiting (delay) agar tidak diblokir
  - Menangani halaman yang tidak ada (404)
  - Progress tracking saat crawling
"""

import requests
import time
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
    )
}
DELAY = 0.8  # detik antar request


def separator(title=""):
    lebar = 56
    if title:
        sisa = lebar - len(title) - 2
        kiri = sisa // 2
        kanan = sisa - kiri
        print(f"\n  {'─'*kiri} {title} {'─'*kanan}")
    else:
        print(f"  {'─'*lebar}")


def progress_bar(sekarang: int, total: int, label: str = "", lebar: int = 25) -> str:
    isi = int(sekarang / total * lebar) if total else 0
    bar = "█" * isi + "░" * (lebar - isi)
    persen = sekarang / total * 100 if total else 0
    return f"  [{bar}] {persen:5.1f}% ({sekarang}/{total}) {label}"


# ─── Demo 1: Crawl Multi-halaman Buku ────────────────────────
def crawl_multipage_buku():
    separator("MULTI-PAGE CRAWLING – BUKU")

    maks_hal = 0
    while True:
        print("\n  Crawl berapa halaman? (1–50, tiap halaman = 20 buku): ", end="")
        try:
            maks_hal = int(input().strip())
            if 1 <= maks_hal <= 50:
                break
            print("  [!] Masukkan 1–50")
        except ValueError:
            print("  [!] Input tidak valid")

    BASE = "https://books.toscrape.com/catalogue/"
    rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

    semua_buku = []
    hal_gagal  = []

    separator("Progress Crawling")
    print()

    for hal in range(1, maks_hal + 1):
        url = f"{BASE}page-{hal}.html"

        try:
            t0 = time.time()
            resp = requests.get(url, headers=HEADERS, timeout=10)
            latency = (time.time() - t0) * 1000

            if resp.status_code == 404:
                print(f"\n  ⚠️  Halaman {hal} tidak ada (404). Berhenti.")
                break

            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "lxml")
            buku_list = soup.select("article.product_pod")

            if not buku_list:
                print(f"\n  ⚠️  Halaman {hal} kosong. Berhenti.")
                break

            for b in buku_list:
                judul  = b.find("h3").find("a").get("title", "?")
                harga  = float(re.sub(r"[^0-9.]", "", b.find("p", class_="price_color").text))
                r_cls  = b.find("p", class_="star-rating")
                rating = rating_map.get(r_cls["class"][1] if r_cls else "", 0)
                semua_buku.append({"judul": judul, "harga": harga, "rating": rating, "halaman": hal})

            # Cek tombol Next
            btn_next = soup.select_one("li.next a")
            ada_next = btn_next is not None

            print(progress_bar(hal, maks_hal, f"Hal {hal} | {len(buku_list)} buku | {latency:.0f}ms | next={'✓' if ada_next else '✗'}"))

            if not ada_next and hal < maks_hal:
                print(f"\n  ℹ️  Tidak ada halaman berikutnya. Total halaman: {hal}")
                break

        except requests.exceptions.Timeout:
            print(f"\n  ⌛ Halaman {hal} timeout, skip.")
            hal_gagal.append(hal)
        except Exception as e:
            print(f"\n  ❌ Error halaman {hal}: {e}")
            hal_gagal.append(hal)

        time.sleep(DELAY)

    # Hasil akhir
    separator("Hasil Crawling")
    print(f"\n  ✅ Total halaman dikrawl : {min(hal, maks_hal)}")
    print(f"  ✅ Total buku terkumpul  : {len(semua_buku)}")
    if hal_gagal:
        print(f"  ⚠️  Halaman gagal        : {hal_gagal}")

    if semua_buku:
        harga_all  = [b["harga"] for b in semua_buku]
        rating_all = [b["rating"] for b in semua_buku]
        print(f"\n  Statistik Keseluruhan:")
        print(f"    Rata-rata harga  : £{sum(harga_all)/len(harga_all):.2f}")
        print(f"    Termurah         : £{min(harga_all):.2f}")
        print(f"    Termahal         : £{max(harga_all):.2f}")
        print(f"    Rating rata-rata : {sum(rating_all)/len(rating_all):.1f} bintang")

        # 5 buku termahal
        separator("5 Buku Termahal")
        termahal = sorted(semua_buku, key=lambda x: x["harga"], reverse=True)[:5]
        print()
        for i, b in enumerate(termahal, 1):
            j = b["judul"][:45] + ".." if len(b["judul"]) > 45 else b["judul"]
            print(f"  {i}. {j:<47} £{b['harga']:.2f}")

        # 5 buku termurah
        separator("5 Buku Termurah")
        termurah = sorted(semua_buku, key=lambda x: x["harga"])[:5]
        print()
        for i, b in enumerate(termurah, 1):
            j = b["judul"][:45] + ".." if len(b["judul"]) > 45 else b["judul"]
            print(f"  {i}. {j:<47} £{b['harga']:.2f}")


# ─── Demo 2: Crawl Multi-halaman Quotes ──────────────────────
def crawl_multipage_quotes():
    separator("MULTI-PAGE CRAWLING – QUOTES")

    maks_hal = 0
    while True:
        print("\n  Crawl berapa halaman? (1–10): ", end="")
        try:
            maks_hal = int(input().strip())
            if 1 <= maks_hal <= 10:
                break
        except ValueError:
            pass
        print("  [!] Masukkan 1–10")

    BASE_URL = "https://quotes.toscrape.com"
    url = f"{BASE_URL}/page/1/"
    semua_quotes = []
    semua_penulis: dict[str, list] = {}
    semua_tags: dict[str, int] = {}
    hal = 0

    separator("Progress Crawling")
    print()

    while hal < maks_hal:
        hal += 1
        try:
            t0 = time.time()
            resp = requests.get(url, headers=HEADERS, timeout=10)
            latency = (time.time() - t0) * 1000

            soup = BeautifulSoup(resp.text, "lxml")
            quotes = soup.select("div.quote")

            if not quotes:
                print(f"\n  ⚠️  Tidak ada konten di halaman {hal}.")
                break

            for q in quotes:
                teks    = q.select_one("span.text").text.strip()
                penulis = q.select_one("small.author").text.strip()
                tags    = [t.text for t in q.select("a.tag")]

                semua_quotes.append({"teks": teks, "penulis": penulis, "tags": tags})

                if penulis not in semua_penulis:
                    semua_penulis[penulis] = []
                semua_penulis[penulis].append(teks)

                for tag in tags:
                    semua_tags[tag] = semua_tags.get(tag, 0) + 1

            # Link next
            btn_next = soup.select_one("li.next a")
            print(progress_bar(hal, maks_hal, f"Hal {hal} | {len(quotes)} quotes | {latency:.0f}ms"))

            if btn_next:
                url = urljoin(BASE_URL, btn_next["href"])
            else:
                print(f"\n  ℹ️  Halaman terakhir tercapai ({hal}).")
                break

        except Exception as e:
            print(f"\n  ❌ Error: {e}")
            break

        time.sleep(DELAY)

    separator("Hasil Crawling")
    print(f"\n  Total kutipan   : {len(semua_quotes)}")
    print(f"  Total penulis   : {len(semua_penulis)}")
    print(f"  Total tag unik  : {len(semua_tags)}")

    separator("Top 5 Penulis (kutipan terbanyak)")
    top_penulis = sorted(semua_penulis.items(), key=lambda x: len(x[1]), reverse=True)[:5]
    print()
    for nama, q_list in top_penulis:
        bar = "█" * len(q_list)
        print(f"  {nama:<30} {bar} ({len(q_list)})")

    separator("Top 10 Tag Populer")
    top_tags = sorted(semua_tags.items(), key=lambda x: x[1], reverse=True)[:10]
    print()
    for tag, cnt in top_tags:
        bar = "█" * cnt + "░" * (max(cnt for _, cnt in top_tags) - cnt)
        print(f"  {tag:<20} {bar[:15]} ({cnt})")


# ─── Demo 3: Demo Rate Limiting & Etika Crawling ─────────────
def demo_rate_limiting():
    separator("RATE LIMITING & ETIKA CRAWLING")
    print("""
  Rate Limiting adalah teknik membatasi kecepatan request
  agar server tidak overload dan kita tidak diblokir.

  Aturan etika crawling:
    1. Cek robots.txt terlebih dahulu
    2. Tambahkan delay antar request (0.5–2 detik)
    3. Gunakan User-Agent yang jelas
    4. Jangan crawl data pribadi tanpa izin
    5. Patuhi Terms of Service situs target
""")
    print("  Demo: cek robots.txt beberapa situs terkenal\n")

    situs = [
        "https://books.toscrape.com",
        "https://quotes.toscrape.com",
        "https://id.wikipedia.org",
    ]

    for s in situs:
        robots_url = s.rstrip("/") + "/robots.txt"
        print(f"  🌐 {robots_url}")
        try:
            resp = requests.get(robots_url, headers=HEADERS, timeout=8)
            if resp.status_code == 200:
                baris = resp.text.strip().split("\n")
                for b in baris[:10]:
                    print(f"     {b}")
                if len(baris) > 10:
                    print(f"     ... ({len(baris)} baris total)")
            else:
                print(f"     Status: {resp.status_code}")
        except Exception as e:
            print(f"     Error: {e}")
        print()
        time.sleep(0.5)

    separator("Simulasi Delay Bertahap")
    print("\n  Mengirim 5 request dengan delay 0.8 detik:\n")
    for i in range(1, 6):
        t0 = time.time()
        requests.get("https://httpbin.org/delay/0", headers=HEADERS, timeout=10)
        elapsed = (time.time() - t0) * 1000
        print(f"  Request {i}: {elapsed:.0f}ms")
        if i < 5:
            time.sleep(0.8)
    print("\n  ✅ Semua request berhasil dengan delay yang aman.")


def jalankan_multi_page():
    print("  ════════════════════════════════════════════════════")
    print("   MODUL 5: MULTI-PAGE & PAGINATION CRAWLING")
    print("  ════════════════════════════════════════════════════")
    print("""
  Data web biasanya tersebar di banyak halaman.
  Teknik pagination crawling:
    • Loop dengan nomor halaman (page=1, page=2, ...)
    • Ikuti link "Next" → href="next-page-url"
    • Berhenti saat tombol Next tidak ada atau 404

  Penting: Gunakan delay (sleep) antar request!
""")
    print("  Pilih demo:")
    print("    [1] Multi-page Buku (books.toscrape.com)")
    print("    [2] Multi-page Quotes (quotes.toscrape.com)")
    print("    [3] Rate Limiting & Etika Crawling")
    print("  Pilihan: ", end="")
    p = input().strip()

    demo_map = {
        "1": crawl_multipage_buku,
        "2": crawl_multipage_quotes,
        "3": demo_rate_limiting,
    }
    if p in demo_map:
        demo_map[p]()
    else:
        print("  [!] Pilihan tidak valid.")

    input("\n  [Tekan Enter untuk kembali ke menu...]")
