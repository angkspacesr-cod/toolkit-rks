# Nama  : AISYAH MAIMANAH
# NIM   : 4332601006
# Kelas : RKS 1A PAGI

import hashlib
import os.path


# Fungsi hash berkas dari Pekan IX
def hash_file(nama):
    with open(nama, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# Soal 1
def cek_integritas(nama):
    file_baseline = f"baseline-{nama}"
    sekarang = hash_file(nama)

    if not os.path.exists(file_baseline):
        # Belum ada baseline -> simpan
        with open(file_baseline, "w") as f:
            f.write(sekarang)
        print(f"Baseline disimpan ke {file_baseline}")
    else:
        # Sudah ada baseline -> bandingkan
        with open(file_baseline, "r") as f:
            tersimpan = f.read().strip()
        if sekarang == tersimpan:
            print(f"AMAN: {nama} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama} berubah!")


def muat_port(nama):
    # Soal 3: tangani berkas yang tidak ada
    daftar = []
    try:
        with open(nama, "r") as f:
            for baris in f:
                teks = baris.strip()
                try:
                    port = int(teks)
                except ValueError:
                    print(f"Dilewati: {teks}")
                    continue
                if 1 <= port <= 65535:
                    daftar.append(port)
                else:
                    print(f"Dilewati: {teks}")
    except FileNotFoundError:
        print(f"{nama} tidak ada, mulai dengan data kosong.")
    return daftar


def simpan_port(nama, daftar):
    with open(nama, "w") as f:
        for port in daftar:
            f.write(f"{port}\n")


# Program utama
ports = muat_port("ports.txt")

while True:
    print("\n=== MENU TOOLKIT RKS ===")
    print("1. Cek port")
    print("2. Tambah port")
    print("3. Cek integritas berkas")
    print("0. Keluar")
    pilihan = input("Pilih [1/2/3/0]: ").strip()

    if pilihan == "1":
        if len(ports) == 0:
            print("Belum ada port untuk dicek.")
        else:
            for p in ports:
                print(f"Port {p} valid")
    elif pilihan == "2":
        teks = input("Masukkan port: ").strip()
        try:
            p = int(teks)
        except ValueError:
            print("Input harus berupa angka.")
            continue
        if 1 <= p <= 65535:
            ports.append(p)
            simpan_port("ports.txt", ports)
            print(f"Port {p} ditambahkan.")
        else:
            print("Port harus 1-65535.")
    elif pilihan == "3":
        nama = input("Nama berkas: ").strip()
        try:
            cek_integritas(nama)
        except FileNotFoundError:
            print(f"Berkas {nama} tidak ditemukan.")
    elif pilihan == "0":
        print("Selesai.")
        break
    else:
        print("Pilihan tidak valid.")