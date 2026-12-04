class Menu:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok  # perbaikan: pakai self.

    def __str__(self):
        return self.nama + " stok " + str(self.stok)


mie = Menu("Mie Ayam", 13000, 5)
print(mie.nama)
print(mie)
