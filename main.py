from roti_tawar import RotiTawar
from roti_manis import RotiManis
from penjualan import Penjualan

daftar_produk = []

while True:
    print("\n===== TOKO ROTI =====")
    print("1. Tambah Produk")
    print("2. Tampilkan Produk")
    print("3. Cari Produk")
    print("4. Ubah Harga")
    print("5. Cek Stok")
    print("6. Penjualan")
    print("7. Keluar")

    pilih = input("Pilih menu: ")

    # Tambah produk
    if pilih == "1":
        jenis = input("1. Roti Tawar / 2. Roti Manis: ")
        kode = input("Kode: ")
        nama = input("Nama: ")
        harga = int(input("Harga: "))

        if jenis == "1":
            ukuran = input("Ukuran: ")
            stok = int(input("Stok: "))
            tepung = input("Jenis tepung: ")
            produk = RotiTawar(
                kode, nama, harga, ukuran, stok, tepung
            )

        elif jenis == "2":
            rasa = input("Rasa: ")
            topping = input("Topping: ")
            stok = int(input("Stok: "))
            produk = RotiManis(
                kode, nama, harga, rasa, topping, stok
            )
        else:
            print("Jenis tidak tersedia!")
            continue

        daftar_produk.append(produk)
        print("Produk berhasil ditambahkan!")

    # Tampilkan produk
    elif pilih == "2":
        for produk in daftar_produk:
            print("----------------")
            produk.tampilkan()

    # Cari produk
    elif pilih == "3":
        kode = input("Masukkan kode: ")
        ditemukan = False

        for produk in daftar_produk:
            if produk.get_kode() == kode:
                produk.tampilkan()
                ditemukan = True

        if not ditemukan:
            print("Produk tidak ditemukan!")

    # Ubah harga
    elif pilih == "4":
        kode = input("Masukkan kode: ")
        ditemukan = False

        for produk in daftar_produk:
            if produk.get_kode() == kode:
                harga = int(input("Harga baru: "))
                produk.ubah_harga(harga)
                print("Harga berhasil diubah!")
                ditemukan = True

        if not ditemukan:
            print("Produk tidak ditemukan!")

    # Cek stok
    elif pilih == "5":
        kode = input("Masukkan kode: ")
        ditemukan = False

        for produk in daftar_produk:
            if produk.get_kode() == kode:
                print("Nama:", produk.get_nama())
                print("Stok:", produk.get_stok())
                ditemukan = True

        if not ditemukan:
            print("Produk tidak ditemukan!")

    # Penjualan
    elif pilih == "6":
        kode = input("Kode transaksi: ")
        pelanggan = input("Nama pelanggan: ")

        jual = Penjualan(kode, pelanggan)

        while True:
            cari = input("Kode produk (0 selesai): ")

            if cari == "0":
                break

            produk_dipilih = None

            for produk in daftar_produk:
                if produk.get_kode() == cari:
                    produk_dipilih = produk

            if produk_dipilih is None:
                print("Produk tidak ditemukan!")
                continue

            jumlah = int(input("Jumlah beli: "))
            jual.tambah_produk(produk_dipilih, jumlah)

        jual.tampilkan()

    # Keluar
    elif pilih == "7":
        print("Terima kasih!")
        break

    else:
        print("Pilihan tidak valid!")