class Penjualan:
    def __init__(self, kode, pelanggan):
        self.__kode = kode
        self.__pelanggan = pelanggan
        self.__daftar_produk = []

    # Menambahkan produk
    def tambah_produk(self, produk, jumlah):
        if produk.kurangi_stok(jumlah):
            total = produk.get_harga() * jumlah
            self.__daftar_produk.append(
                (produk.get_nama(), jumlah, total)
            )
            print("Berhasil ditambahkan!")
        else:
            print("Stok tidak cukup!")

    # Menghitung total
    def hitung_total(self):
        total = 0
        for data in self.__daftar_produk:
            total += data[2]
        return total

    # Menampilkan transaksi
    def tampilkan(self):
        print("Kode transaksi:", self.__kode)
        print("Pelanggan:", self.__pelanggan)

        for data in self.__daftar_produk:
            print(data[0], "x", data[1], "=", data[2])

        print("Total bayar:", self.hitung_total())