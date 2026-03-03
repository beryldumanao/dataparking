import time
import os

parkir = ["kosong" for _ in range(10)]

# Efek ketik
def ketik(teks, delay=0.015):
    for c in teks:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()

# Membersihkan layar
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Header
def header(judul):
    print("\n" + "="*60)
    print(judul.center(60))
    print("="*60)

while True:
    clear()
    header("SELAMAT DATANG DI ZONA PARKIR OTOMATIS")
    ketik("Tempat parkir modern dengan sistem otomatis dan interaktif 🚗✨", 0.01)
    print("-"*60)
    print("1. Lihat Isi Parkir")
    print("2. Daftar Parkir")
    print("3. Keluar Parkir")
    print("4. Keluar Program")
    print("-"*60)

    user_input = input("Masukkan angka pilihan: ")

    if user_input.strip() == "":
        ketik("⚠ Input tidak boleh kosong!", 0.02)
        time.sleep(1)
        continue

    # ======================= MENU 1 =======================
    if user_input == "1":
        clear()
        header("LIHAT ISI PARKIR")
        for i, data in enumerate(parkir, start=1):
            print(f"{i:2}. {data}")
        print(" 0. Kembali")

        pilih = input("\nPilih nomor tempat: ")

        if pilih.strip() == "":
            ketik("⚠ Input tidak boleh kosong!")
            continue
        if not pilih.isdigit():
            ketik("⚠ Input harus berupa angka!")
            continue

        pilih = int(pilih)
        if pilih == 0:
            continue
        if pilih < 1 or pilih > 10:
            ketik("⚠ Nomor tempat tidak valid!")
            continue

        ketik(f"📍 Isi tempat parkir nomor {pilih}: {parkir[pilih-1]}")

    # ======================= MENU 2 =======================
    elif user_input == "2":
        clear()
        header("DAFTAR PARKIR")
        for i, data in enumerate(parkir, start=1):
            print(f"{i:2}. {data}")
        print(" 0. Kembali")

        pilih = input("\nPilih nomor tempat: ")

        if pilih.strip() == "":
            ketik("⚠ Input tidak boleh kosong!")
            continue
        if not pilih.isdigit():
            ketik("⚠ Input harus angka!")
            continue

        pilih = int(pilih)
        if pilih == 0:
            continue
        if pilih < 1 or pilih > 10:
            ketik("⚠ Nomor tempat tidak valid!")
            continue

        header("PILIH JENIS KENDARAAN")
        print("1. 🚴 Sepeda")
        print("2. 🏍  Motor")
        print("3. 🚗 Mobil")
        print("0. Kembali")

        jenis = input("Jenis kendaraan: ")

        if jenis.strip() == "":
            ketik("⚠ Input tidak boleh kosong!")
            continue
        if jenis == "0":
            continue

        if jenis == "1":
            parkir[pilih - 1] = "Sepeda"
        elif jenis == "2":
            parkir[pilih - 1] = "Motor"
        elif jenis == "3":
            parkir[pilih - 1] = "Mobil"
        else:
            ketik("⚠ Pilihan tidak valid!")
            continue

        ketik("\n✔ Kendaraan berhasil diparkir!", 0.02)
        time.sleep(1)

    # ======================= MENU 3 =======================
    elif user_input == "3":
        clear()
        header("KELUAR PARKIR")
        for i, data in enumerate(parkir, start=1):
            print(f"{i:2}. {data}")
        print(" 0. Kembali")

        keluar = input("\nMasukkan nomor tempat parkir: ")

        if keluar.strip() == "":
            ketik("⚠ Input tidak boleh kosong!")
            continue
        if not keluar.isdigit():
            ketik("⚠ Input harus angka!")
            continue

        keluar = int(keluar)
        if keluar == 0:
            continue
        if keluar < 1 or keluar > 10:
            ketik("⚠ Nomor tidak valid!")
            continue

        if parkir[keluar - 1] == "kosong":
            ketik("⚠ Tempat ini masih kosong!")
            continue

        jam_masuk = input("Masukkan Jam Masuk (angka): ")
        if not jam_masuk.isdigit():
            ketik("⚠ Jam masuk tidak valid!")
            continue

        jam_keluar = input("Masukkan Jam Keluar (angka): ")
        if not jam_keluar.isdigit():
            ketik("⚠ Jam keluar tidak valid!")
            continue

        jam_masuk = int(jam_masuk)
        jam_keluar = int(jam_keluar)

        lama_parkir = jam_keluar - jam_masuk
        if lama_parkir < 0:
            lama_parkir = 0

        kendaraan = parkir[keluar - 1]
        tarif = {"Sepeda": 1000, "Motor": 2000, "Mobil": 3000}

        biaya = lama_parkir * tarif[kendaraan]
        if biaya == 0:
            biaya = tarif[kendaraan]

        header("RINCIAN PEMBAYARAN")
        ketik(f"Lama Parkir : {lama_parkir} jam", 0.01)
        ketik(f"Biaya Parkir: Rp {biaya:,}", 0.01)
        print("-"*60)

        parkir[keluar - 1] = "kosong"

        ketik("\n✔ Kendaraan telah keluar. Terima kasih!", 0.02)

        # ⬇⬅ Tambahan penting: jeda agar user membaca rincian
        input("\nTekan ENTER untuk kembali ke menu...")


    # ======================= MENU 4 =======================
    elif user_input == "4":
        clear()
        header("PROGRAM BERHENTI")
        ketik("Terima kasih telah menggunakan layanan parkir! 🚗✨")
        break

    else:
        ketik("⚠ Pilihan tidak valid!", 0.02)
        time.sleep(1)
