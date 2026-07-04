import urllib.request
import urllib.error
import os
from datetime import datetime

# Pastikan folder doc ada
os.makedirs("doc", exist_ok=True)

def ambil_daftar():
    try:
        with open("dot/wordlist_dir.txt", "r", encoding="utf-8") as f:
            return [baris.strip() for baris in f if baris.strip() and not baris.startswith("#")]
    except:
        return [
            "admin", "login", "dashboard", "config", "backup",
            "api", "robots.txt", "sitemap.xml", ".git", ".env",
            "phpinfo.php", "install", "setup", "upload"
        ]

def pindai(url):
    url = url.rstrip("/")
    daftar = ambil_daftar()
    ditemukan = []
    print(f"\nMemindai: {url}")
    print(f"Total lokasi diuji: {len(daftar)}")
    print("-" * 40)

    for nama in daftar:
        alamat = f"{url}/{nama}"
        try:
            req = urllib.request.Request(alamat, headers={"User-Agent": "Mozilla/5.0"})
            res = urllib.request.urlopen(req, timeout=5)
            kode = res.status
            if kode == 200:
                print(f"✅ DITEMUKAN | {kode} | /{nama}")
                ditemukan.append(f"/{nama} (Kode {kode})")
            elif kode in [301, 302, 401, 403]:
                print(f"⚠️  ADA TAPI TERBATAS | {kode} | /{nama}")
                ditemukan.append(f"/{nama} (Kode {kode})")
        except urllib.error.HTTPError as e:
            if e.code in [401, 403]:
                print(f"⚠️  TERLINDUNGI | {e.code} | /{nama}")
                ditemukan.append(f"/{nama} (Kode {e.code})")
            # Lewati 404 tanpa tampil
        except Exception:
            continue

    if not ditemukan:
        print("\n❌ Tidak ada direktori/file umum yang ditemukan.")
        ditemukan.append("Tidak ada yang ditemukan")

    simpan_hasil(url, ditemukan)

def simpan_hasil(url, daftar):
    lokasi = "doc/hasil_dirscan.txt"
    with open(lokasi, "a", encoding="utf-8") as f:
        f.write(f"\nWaktu: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        f.write(f"Target: {url}\n")
        f.write("Lokasi yang ditemukan:\n")
        for d in daftar:
            f.write(f"- {d}\n")
        f.write("-" * 50 + "\n")
    print(f"\n✅ Hasil otomatis disimpan ke: {lokasi}")
