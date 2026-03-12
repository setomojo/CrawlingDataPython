"""
MODUL 4: EXPORT DATA (CSV & JSON)
====================================
Setelah data berhasil di-crawl, langkah penting berikutnya
adalah menyimpan data ke format yang dapat digunakan:
  - CSV  : mudah dibuka di Excel, diproses dengan pandas
  - JSON : format standar API, mudah dibaca program lain
  - TXT  : laporan sederhana

Library: csv, json (built-in Python)
"""

import csv
import json
import os
import re
import time
import requests
from bs4 import BeautifulSoup
from datetime import datetime


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
    )
}

OUTPUT_DIR = "output"


def separator(title=""):
    lebar = 56
    if title:
        sisa = lebar - len(title) - 2
        kiri = sisa // 2
        kanan = sisa - kiri
        print(f"\n  {'─'*kiri} {title} {'─'*kanan}")
    else:
        print(f"  {'─'*lebar}")


def pastikan_folder():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def crawl_buku(jumlah: int = 20) -> list[dict]:
    """Crawl data buku dari books.toscrape.com."""
    rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    hasil = []
    halaman = 1
    base = "https://books.toscrape.com/catalogue/"

    print(f"\n  🕸  Crawling {jumlah} buku...\n")

    while len(hasil) < jumlah:
        url = f"https://books.toscrape.com/catalogue/page-{halaman}.html"
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
            if resp.status_code == 404:
                break
            soup = BeautifulSoup(resp.text, "lxml")
        except Exception as e:
            print(f"  ❌ Error halaman {halaman}: {e}")
            break

        buku_list = soup.select("article.product_pod")
        if not buku_list:
            break

        for b in buku_list:
            if len(hasil) >= jumlah:
                break
            judul   = b.find("h3").find("a").get("title", "?")
            harga_s = b.find("p", class_="price_color").text.strip()
            harga   = float(re.sub(r"[^0-9.]", "", harga_s))
            r_cls   = b.find("p", class_="star-rating")
            rating  = rating_map.get(r_cls["class"][1] if r_cls else "", 0)
            avail   = b.find("p", class_="instock").text.strip() if b.find("p", class_="instock") else "N/A"
            link    = base + b.find("h3").find("a").get("href", "")

            hasil.append({
                "no":      len(hasil) + 1,
                "judul":   judul,
                "harga":   harga,
                "rating":  rating,
                "status":  avail,
                "url":     link,
                "crawled": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            })

        bar = "█" * int(len(hasil) / jumlah * 20) + "░" * (20 - int(len(hasil) / jumlah * 20))
        print(f"  [{bar}] {len(hasil)}/{jumlah} buku", end="\r")
        halaman += 1
        time.sleep(0.5)

    print()
    return hasil


def export_csv(data: list[dict], filename: str):
    """Ekspor data ke file CSV."""
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        if not data:
            return
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    return path


def export_json(data: list[dict], filename: str):
    """Ekspor data ke file JSON."""
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return path


def export_txt_laporan(data: list[dict], filename: str):
    """Ekspor laporan teks terformat."""
    path = os.path.join(OUTPUT_DIR, filename)
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rating_emoji = {1: "⭐", 2: "⭐⭐", 3: "⭐⭐⭐", 4: "⭐⭐⭐⭐", 5: "⭐⭐⭐⭐⭐"}

    with open(path, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("  LAPORAN CRAWLING DATA - BOOKS.TOSCRAPE.COM\n")
        f.write(f"  Dibuat: {waktu}\n")
        f.write("=" * 60 + "\n\n")

        f.write(f"  Total buku   : {len(data)}\n")
        harga_list = [d["harga"] for d in data]
        f.write(f"  Rata-rata harga: £{sum(harga_list)/len(harga_list):.2f}\n")
        f.write(f"  Harga terendah : £{min(harga_list):.2f}\n")
        f.write(f"  Harga tertinggi: £{max(harga_list):.2f}\n\n")

        f.write("-" * 60 + "\n")
        f.write(f"  {'No':<4} {'Judul':<40} {'Harga':>8}  {'Rating'}\n")
        f.write("-" * 60 + "\n")
        for d in data:
            j = d["judul"][:38] + ".." if len(d["judul"]) > 38 else d["judul"]
            r = rating_emoji.get(d["rating"], str(d["rating"]))
            f.write(f"  {d['no']:<4} {j:<40} £{d['harga']:>6.2f}  {r}\n")

    return path


def demo_export():
    """Demo crawl data lalu ekspor ke CSV, JSON, TXT."""
    separator("CRAWL & EXPORT DATA")
    pastikan_folder()

    jumlah = 0
    while True:
        print("\n  Berapa buku yang ingin di-crawl? (5–40): ", end="")
        try:
            jumlah = int(input().strip())
            if 5 <= jumlah <= 40:
                break
            print("  [!] Masukkan angka 5–40")
        except ValueError:
            print("  [!] Input tidak valid")

    data = crawl_buku(jumlah)
    if not data:
        print("  ❌ Tidak ada data yang berhasil di-crawl.")
        return

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")

    separator("Ekspor Data")
    print()

    # CSV
    csv_path = export_csv(data, f"buku_{ts}.csv")
    print(f"  ✅ CSV  → {csv_path} ({os.path.getsize(csv_path):,} bytes)")

    # JSON
    json_path = export_json(data, f"buku_{ts}.json")
    print(f"  ✅ JSON → {json_path} ({os.path.getsize(json_path):,} bytes)")

    # TXT
    txt_path = export_txt_laporan(data, f"laporan_{ts}.txt")
    print(f"  ✅ TXT  → {txt_path} ({os.path.getsize(txt_path):,} bytes)")

    separator("Preview CSV (5 baris pertama)")
    with open(csv_path, encoding="utf-8") as f:
        lines = f.readlines()
    print()
    for line in lines[:6]:
        print(f"  {line.rstrip()[:70]}")

    separator("Preview JSON (3 item pertama)")
    print()
    preview = json.loads(open(json_path, encoding="utf-8").read())
    for item in preview[:3]:
        print(f"  {json.dumps(item, ensure_ascii=False)[:80]}")


def demo_baca_file():
    """Demo membaca kembali file yang sudah disimpan."""
    separator("MEMBACA FILE HASIL CRAWL")
    pastikan_folder()

    if not os.path.exists(OUTPUT_DIR):
        print("\n  [!] Folder output belum ada. Jalankan demo Export terlebih dahulu.")
        return

    csv_files  = [f for f in os.listdir(OUTPUT_DIR) if f.endswith(".csv")]
    json_files = [f for f in os.listdir(OUTPUT_DIR) if f.endswith(".json")]

    if not csv_files and not json_files:
        print("\n  [!] Belum ada file. Jalankan demo Export terlebih dahulu.")
        return

    print(f"\n  File tersedia di folder '{OUTPUT_DIR}/':\n")
    semua = sorted(os.listdir(OUTPUT_DIR))
    for i, f in enumerate(semua, 1):
        path = os.path.join(OUTPUT_DIR, f)
        size = os.path.getsize(path)
        print(f"    [{i}] {f:<40} {size:>8,} bytes")

    if csv_files:
        separator("Analisis Data dari CSV")
        csv_path = os.path.join(OUTPUT_DIR, sorted(csv_files)[-1])
        with open(csv_path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)

        harga = [float(d["harga"]) for d in data]
        rating = [int(d["rating"]) for d in data]

        print(f"\n  File    : {os.path.basename(csv_path)}")
        print(f"  Records : {len(data)}")
        print(f"  Kolom   : {', '.join(data[0].keys()) if data else '-'}")
        print(f"\n  Statistik:")
        print(f"    Rata-rata harga  : £{sum(harga)/len(harga):.2f}")
        print(f"    Median harga     : £{sorted(harga)[len(harga)//2]:.2f}")
        print(f"    Harga tertinggi  : £{max(harga):.2f}")
        print(f"    Harga terendah   : £{min(harga):.2f}")
        print(f"    Rata-rata rating : {sum(rating)/len(rating):.1f} bintang")

        # Distribusi rating
        print(f"\n  Distribusi Rating:")
        for r in range(1, 6):
            cnt = rating.count(r)
            bar = "█" * cnt
            print(f"    {'⭐'*r:<12} {bar} ({cnt})")


def jalankan_export_data():
    print("  ════════════════════════════════════════════════════")
    print("   MODUL 4: EXPORT DATA (CSV & JSON)")
    print("  ════════════════════════════════════════════════════")
    print("""
  Setelah crawling, data perlu disimpan ke format
  yang dapat digunakan untuk analisis selanjutnya:

    CSV  → mudah dibuka Excel, diproses pandas
    JSON → format API, digunakan program lain
    TXT  → laporan yang mudah dibaca manusia

  File disimpan di folder: ./output/
""")
    print("  Pilih demo:")
    print("    [1] Crawl & Export ke CSV, JSON, TXT")
    print("    [2] Baca & Analisis File yang Sudah Ada")
    print("  Pilihan: ", end="")
    p = input().strip()

    demo_map = {"1": demo_export, "2": demo_baca_file}
    if p in demo_map:
        demo_map[p]()
    else:
        print("  [!] Pilihan tidak valid.")

    input("\n  [Tekan Enter untuk kembali ke menu...]")
