import statistics
from tabulate import tabulate
import nilai


def lengkapi(data):
    hasil = []
    for nama, tugas, uts, uas in data:
        akhir = round(nilai.hitung_akhir(tugas, uts, uas), 2)
        huruf = nilai.konversi_huruf(akhir)
        hasil.append([nama, tugas, uts, uas, akhir, huruf])
    return hasil


def ringkasan(data_lengkap):
    kolom = [baris[4] for baris in data_lengkap]
    return {
        "rata-rata": round(statistics.mean(kolom), 2),
        "median": round(statistics.median(kolom), 2),
        "tertinggi": max(kolom),
        "terendah": min(kolom),
    }


def tabel(data_lengkap):
    return tabulate(data_lengkap,
                    headers=["Nama", "Tugas", "UTS", "UAS", "Akhir", "Huruf"],
                    tablefmt="grid")
