#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════╗
║       APLIKASI CRAWLING DATA SEDERHANA – PYTHON          ║
║       Mencakup: HTTP Request, HTML Parsing,              ║
║       Scraping Konten, Export CSV/JSON, Multi-page       ║
╚══════════════════════════════════════════════════════════╝
"""

import os
import sys

# Cek dependensi
DEPS_MISSING = []
try:
    import requests
except ImportError:
    DEPS_MISSING.append("requests")
try:
    from bs4 import BeautifulSoup
except ImportError:
    DEPS_MISSING.append("beautifulsoup4")

if DEPS_MISSING:
    print("\n  [!] Library berikut belum terinstal:")
    for d in DEPS_MISSING:
        print(f"      pip install {d}")
    print("\n  Jalankan: pip install -r requirements.txt\n")
    sys.exit(1)

from modules.http_request    import jalankan_http_request
from modules.html_parser     import jalankan_html_parser
from modules.scrape_konten   import jalankan_scrape_konten
from modules.export_data     import jalankan_export_data
from modules.multi_page      import jalankan_multi_page


def clear():
    os.system("clear" if os.name == "posix" else "cls")


def header():
    print()
    print("  ╔══════════════════════════════════════════════════════╗")
    print("  ║        APLIKASI CRAWLING DATA SEDERHANA              ║")
    print("  ║              Python · requests · BeautifulSoup       ║")
    print("  ╚══════════════════════════════════════════════════════╝")
    print()


def menu():
    print("  ┌──────────────────────────────────────────────────────┐")
    print("  │               PILIH MODUL MATERI                    │")
    print("  ├──────────────────────────────────────────────────────┤")
    print("  │  [1]  Modul 1 – HTTP Request & Response              │")
    print("  │  [2]  Modul 2 – HTML Parsing (BeautifulSoup)         │")
    print("  │  [3]  Modul 3 – Scraping Konten Web                  │")
    print("  │  [4]  Modul 4 – Export Data (CSV & JSON)             │")
    print("  │  [5]  Modul 5 – Multi-page & Pagination Crawling     │")
    print("  │  [0]  Keluar                                          │")
    print("  └──────────────────────────────────────────────────────┘")
    print("  Pilihan: ", end="")


def main():
    modul_map = {
        "1": jalankan_http_request,
        "2": jalankan_html_parser,
        "3": jalankan_scrape_konten,
        "4": jalankan_export_data,
        "5": jalankan_multi_page,
    }

    while True:
        clear()
        header()
        menu()

        pilihan = input().strip()

        if pilihan == "0":
            print("\n  Terima kasih! Sampai jumpa.\n")
            break
        elif pilihan in modul_map:
            print()
            modul_map[pilihan]()
        else:
            input("\n  [!] Pilihan tidak tersedia. Tekan Enter...")


if __name__ == "__main__":
    main()
