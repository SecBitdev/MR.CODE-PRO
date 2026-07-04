import socket
import os
from datetime import datetime

def pindai(target):
    # Pastikan folder doc ada
    os.makedirs("doc", exist_ok=True)

    port_umum = [21,22,80,443,3306,8080,8443]
    layanan = {
        21:"FTP", 22:"SSH", 80:"HTTP", 443:"HTTPS",
        3306:"MySQL", 8080:"Web Alt", 8443:"SSL Alt"
    }

    print(f"\nMemindai target: {target}")
    print(f"Total port diuji: {len(port_umum)}")
    print("-" * 30)

    terbuka = []
    for port in port_umum:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        hasil = sock.connect_ex((target, port))
        if hasil == 0:
            nama = layanan.get(port, "Tidak diketahui")
            print(f"PORT {port:4} | TERBUKA | {nama}")
            terbuka.append(f"{port} ({nama})")
        sock.close()

    if not terbuka:
        print("Tidak ada port terbuka yang terdeteksi.")

    simpan_hasil(target, terbuka)

def simpan_hasil(target, daftar):
    lokasi = "doc/hasil_portscan.txt"
    with open(lokasi, "a", encoding="utf-8") as f:
        f.write(f"\nWaktu: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        f.write(f"Target: {target}\n")
        f.write("Port terbuka:\n")
        if daftar:
            for p in daftar:
                f.write(f"- {p}\n")
        else:
            f.write("- Tidak ada port terbuka\n")
        f.write("-" * 50 + "\n")
    print(f"\n✅ Hasil otomatis disimpan ke: {lokasi}")
