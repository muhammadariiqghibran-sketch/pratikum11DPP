class Menu:
    def __init__(self, nama, stok):
        self.nama = nama
        self.stok = stok

    def habis(self):
        return self.stok == 0


jus = Menu("Jus Alpukat", 5)
if jus.habis():  # perbaikan: tanda kurung memanggil method
    print("Maaf,", jus.nama, "habis")
else:
    print("Silakan,", jus.nama, "tersedia")
print(jus.habis())
