class ProdukRoti:
    def __init__(self, kode, nama, harga):
        self.__kode = kode
        self.__nama = nama
        self.__harga = harga

    # Getter
    def get_kode(self):
        return self.__kode

    def get_nama(self):
        return self.__nama

    def get_harga(self):
        return self.__harga

    # Mengubah harga
    def ubah_harga(self, harga):
        self.__harga = harga

    # Menampilkan produk
    def tampilkan(self):
        print("Kode:", self.__kode)
        print("Nama:", self.__nama)
        print("Harga:", self.__harga)