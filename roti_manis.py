from produk_roti import ProdukRoti

class RotiManis(ProdukRoti):
    def __init__(self, kode, nama, harga, rasa, topping, stok):
        super().__init__(kode, nama, harga)
        self.__rasa = rasa
        self.__topping = topping
        self.__stok = stok

    def get_stok(self):
        return self.__stok

    def kurangi_stok(self, jumlah):
        if jumlah <= self.__stok and jumlah > 0:
            self.__stok -= jumlah
            return True
        return False

    def tampilkan(self):
        super().tampilkan()
        print("Rasa:", self.__rasa)
        print("Topping:", self.__topping)
        print("Stok:", self.__stok)