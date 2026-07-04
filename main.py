#!/usr/bin/env python3
import os
import sys
os.makedirs("doc", exist_ok=True)
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def tampilkan_judul():
    os.system("clear")
    print("=" * 44)
    print("           MR.CODE PRO v3.0")
    print("  Alat Keamanan Web & Bug Hunter")
    print("=" * 44)
    print("Waktu:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("Struktur: main.py | library/ | dot/ | doc/")
    print("-" * 44)

def tampilkan_menu():
    print("\nMENU UTAMA")
    print("1. Pemindai Port & Layanan")
    print("2. Deteksi Semua Jenis XSS")
    print("3. Deteksi SQL Injection")
    print("4. Deteksi LFI / Path Traversal")
    print("5. Pemetaan Direktori Tersembunyi")
    print("6. Cek Header Keamanan")
    print("7. Lihat Pustaka Payload")
    print("8. Buka Folder Hasil")
    print("0. Keluar")
    print("-" * 44)

def jalankan_alat(pilihan):
    try:
        if pilihan == "1":
            from library import portscan
            target = input("Alamat target: ").strip()
            portscan.pindai(target)

        elif pilihan == "2":
            from library import xss
            print("\nPilih jenis: 1.Reflected 2.Stored 3.DOM")
            jenis = input("Pilihan: ").strip()
            url = input("URL lengkap: ").strip()
            xss.cek(url, jenis)

        elif pilihan == "3":
            from library import sqli
            url = input("URL + parameter (?id=1): ").strip()
            sqli.cek(url)

        elif pilihan == "4":
            from library import lfi
            url = input("URL + parameter (?page=): ").strip()
            lfi.cek(url)

        elif pilihan == "5":
            from library import dirscan
            url = input("URL target: ").strip()
            dirscan.pindai(url)

        elif pilihan == "6":
            from library import header
            url = input("URL target: ").strip()
            header.cek(url)

        elif pilihan == "7":
            print("\nDAFTAR FILE DI FOLDER dot/:")
            for f in os.listdir("dot"):
                print("-", f)

        elif pilihan == "8":
            print("\nLOKASI FOLDER HASIL:", os.path.abspath("doc"))

        elif pilihan == "0":
            print("Selesai.")
            sys.exit(0)

        else:
            print("Pilihan tidak ada.")

    except ImportError:
        print("Modul alat belum dibuat di folder library.")
    except Exception as e:
        print("Kesalahan:", str(e))

if __name__ == "__main__":
    while True:
        tampilkan_judul()
        tampilkan_menu()
        pilih = input("Masukkan pilihan: ").strip()
        jalankan_alat(pilih)
        input("\nTekan Enter kembali...")
