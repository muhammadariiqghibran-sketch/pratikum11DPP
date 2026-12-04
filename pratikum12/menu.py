def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


class Menu:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self._stok = stok
        self.terjual = 0

    def sisa_stok(self):
        return self._stok

    def tersedia(self, jumlah):
        return 0 < jumlah <= self._stok

    def kurangi_stok(self, jumlah):
        if not self.tersedia(jumlah):
            return False
        self._stok -= jumlah
        self.terjual += jumlah
        return True

    def tambah_stok(self, jumlah):  # bonus
        self._stok += jumlah
        self.terjual -= jumlah

    def __str__(self):
        return f"{self.nama} {rupiah(self.harga)} (stok {self._stok})"


if __name__ == "__main__":
    print(rupiah(15000))  # Rp15.000
    m = Menu("Es Teh", 4000, 5)
    print(m)  # Es Teh Rp4.000 (stok 5)
    print(m.kurangi_stok(3), m.sisa_stok(), m.terjual)  # True 2 3
    print(m.kurangi_stok(3), m.sisa_stok(), m.terjual)  # False 2 3
