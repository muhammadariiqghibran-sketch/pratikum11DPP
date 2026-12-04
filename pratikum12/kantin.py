from pesanan import Pesanan


class Kantin:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_menu = []
        self.daftar_pesanan = []

    def tambah_menu(self, menu):
        self.daftar_menu.append(menu)

    def cari_menu(self, nama):
        for menu in self.daftar_menu:
            if menu.nama == nama:
                return menu
        return None

    def buat_pesanan(self, pembeli, mahasiswa):
        p = Pesanan(len(self.daftar_pesanan) + 1, pembeli, mahasiswa)
        self.daftar_pesanan.append(p)
        return p

    def pendapatan(self):
        total = 0
        for p in self.daftar_pesanan:
            total += p.total()
        return total

    def terlaris(self):
        terbaik = self.daftar_menu[0]
        for menu in self.daftar_menu:
            if menu.terjual > terbaik.terjual:  # ">" menjaga yang lebih dulu jika seri
                terbaik = menu
        return terbaik

    def menu_habis(self):
        return [m.nama for m in self.daftar_menu if m.sisa_stok() == 0]
