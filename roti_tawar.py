from produk_roti import ProdukRoti

# Class roti tawar
class RotiTawar(ProdukRoti):
    def __init__(self, kode, nama, harga, ukuran, stok, tepung):
        super().__init__(kode, nama, harga)

        self.__ukuran = ukuran
        self.__stok = stok
        self.__tepung = tepung

    def get_stok(self):
        return self.__stok

    # Mengurangi stok
    def kurangi_stok(self, jumlah):
        if jumlah > 0 and jumlah <= self.__stok:
            self.__stok -= jumlah
            return True
        return False

    # Menampilkan data
    def tampilkan(self):
        super().tampilkan()
        print("Ukuran:", self.__ukuran)
        print("Stok:", self.__stok)
        print("Tepung:", self.__tepung)
