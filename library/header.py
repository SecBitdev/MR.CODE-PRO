import urllib.request
import os
from datetime import datetime

os.makedirs("doc", exist_ok=True)

def cek(url):
    daftar_cek = [
        ("X-Frame-Options", "Mencegah serangan Clickjacking"),
        ("X-XSS-Protection", "Filter deteksi XSS bawaan peramban"),
        ("Content-Security-Policy", "Membatasi sumber daya yang boleh dimuat"),
        ("Strict-Transport-Security", "Memaksa penggunaan koneksi HTTPS"),
        ("X-Content-Type-Options", "Mencegah peniruan jenis berkas"),
        ("Referrer-Policy", "Mengontrol informasi pengarah yang dikirim"),
        ("Permissions-Policy", "Membatasi fitur peramban yang boleh dipakai")
    ]

    temuan = []
    print(f"\nMemeriksa: {url}")
    print("-" * 50)

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        res = urllib.request.urlopen(req, timeout=8)
        header = res.headers

        for nama, fungsi in daftar_cek:
            nilai = header.get(nama, None)
            if nilai:
                print(f"✅ ADA | {nama}")
                print(f"   Nilai: {nilai}")
                print(f"   Fungsi: {fungsi}\n")
                temuan.append(f"{nama}: ADA → {nilai}")
            else:
                print(f"❌ TIDAK ADA | {nama}")
                print(f"   Fungsi: {fungsi}\n")
                temuan.append(f"{nama}: TIDAK ADA")

    except Exception as e:
        print(f"❌ Gagal terhubung: {str(e)}")
        temuan.append("Gagal terhubung ke target")

    simpan_hasil(url, temuan)

def simpan_hasil(url, temuan):
    lokasi = "doc/hasil_header.txt"
    with open(lokasi, "a", encoding="utf-8") as f:
        f.write(f"\nWaktu: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        f.write(f"Target URL: {url}\n")
        f.write("Hasil Pemeriksaan Header Keamanan:\n")
        for t in temuan:
            f.write(f"- {t}\n")
        f.write("-" * 50 + "\n")
    print(f"✅ Hasil otomatis disimpan ke: {lokasi}")
