from menu import rupiah


class Pesanan:
    DISKON_MAHASISWA = 0.1

    def __init__(self, nomor, pembeli, mahasiswa):
        self.nomor = nomor
        self.pembeli = pembeli
        self.mahasiswa = mahasiswa
        self.item = []

    def tambah(self, menu, jumlah):
        if menu.kurangi_stok(jumlah):
            self.item.append([menu, jumlah])
            return True
        return False

    def subtotal(self):
        total = 0
        for menu, jumlah in self.item:
            total += menu.harga * jumlah
        return total

    def diskon(self):
        if self.mahasiswa:
            return round(self.subtotal() * self.DISKON_MAHASISWA)
        return 0

    def total(self):
        return self.subtotal() - self.diskon()

    def struk(self):
        status = "mahasiswa" if self.mahasiswa else "umum"
        baris = [f"Pesanan #{self.nomor} - {self.pembeli} ({status})"]
        for menu, jumlah in self.item:
            baris.append(f"  {menu.nama} x{jumlah} = {rupiah(menu.harga * jumlah)}")
        baris.append("  Subtotal: " + rupiah(self.subtotal()))
        baris.append("  Diskon  : " + rupiah(self.diskon()))
        baris.append("  Total   : " + rupiah(self.total()))
        return "\n".join(baris)

    def batal(self):  # bonus
        for menu, jumlah in self.item:
            menu.tambah_stok(jumlah)
        self.item = []


if __name__ == "__main__":
    from menu import Menu
    es = Menu("Es Teh", 4000, 5)
    p = Pesanan(1, "Citra", True)
    print(p.tambah(es, 2), p.tambah(es, 9))  # True False
    print(p.subtotal(), p.diskon(), p.total())  # 8000 800 7200
    print(p.struk())
