# Tugas Akhir Algoritma dan Pemrograman Dasar - Kelompok 1
# Anggota 1 (Ketua) : Raditya - 256250128
# Anggota 2         : Jamal - 256250131
# Anggota 3         : Moh.Safi'i - 246250092
# Anggota 4         : Muammar - 236250045

# DATA MENU
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga = [15000, 12000, 18000, 10000]
stok = [10, 8, 5, 12]

nama_file = "laporan_warkop_walikota.txt"

# Raditya - 256250128
def raditya_proses_pesanan():
    jumlah = [0, 0, 0, 0]
    while True:
        print("\n===== MENU WARKOP WALIKOTA =====")
        for i in range(len(nama_menu)):
            print(str(i + 1) + ". " + nama_menu[i] + " | " + kategori[i] + " | Rp." + str(harga[i]) + " | Stok tersedia: " + str(stok[i] - jumlah[i]))
        print("0. Selesai memilih")

        pilih = input("Pilih menu: ")

        if pilih == "0":
            break
        elif pilih not in ["1", "2", "3", "4"]:
            print("Pilihan menu tidak tersedia.")
        else:
            indeks = int(pilih) - 1
            porsi = input("Masukkan jumlah porsi: ")

            if not porsi.isdecimal() or int(porsi) <= 0:
                print("Jumlah porsi harus berupa angka lebih dari 0.")
            elif int(porsi) > stok[indeks] - jumlah[indeks]:
                print("Stok tidak cukup. Silakan masukkan jumlah lain.")
            else:
                jumlah[indeks] += int(porsi)
                print("Menu berhasil ditambahkan.")

    if jumlah != [0, 0, 0, 0]:
        konfirmasi = input("Konfirmasi pesanan? (y/n): ")
        if konfirmasi.lower() == "y":
            for i in range(len(stok)):
                stok[i] -= jumlah[i]
            print("Pesanan dikonfirmasi.")
        else:
            print("Pesanan dibatalkan.")
            jumlah = [0, 0, 0, 0]

    return jumlah

# Jamal - 256250131
def jamal_hitung_diskon_biaya(j_subtotal, j_jumlah):
    diskon = 0
    if j_subtotal > 50000:
        diskon = j_subtotal * 10 // 100
    biaya = 2000
    if j_jumlah[0] > 2:
        biaya = 0
    return [diskon, biaya]

# Moh.Safi'i - 246250092
def Moh_safi_i_cek_voucher(kode, pelanggan):
    digit_akhir_nim = 8
    kode = kode.upper()
    tiga_huruf = pelanggan[0:3].upper()

    if len(kode) != 8:
        return False
    elif len(tiga_huruf) != 3:
        return False
    elif kode[0:3] != tiga_huruf:
        return False
    elif kode[3:6] != "000":
        return False
    elif not kode[6:8].isdecimal():
        return False
    elif int(kode[6]) + int(kode[7]) != digit_akhir_nim:
        return False
    else:
        return True
