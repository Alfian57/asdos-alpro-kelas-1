# Program rekap nilai mahasiswa secara modular menggunakan modul nilai.py dan pesan.py.

# Mengimpor fungsi perhitungan dari modul nilai dan fungsi tampilan dari modul pesan.
from nilai import hitung_nilai_akhir, tentukan_predikat
from pesan import cetak_hasil


# Meminta input nama dan komponen nilai (dikonversi ke float agar menerima angka desimal).
nama = input("Masukkan nama mahasiswa: ")
nilai_tugas = float(input("Masukkan nilai tugas: "))
nilai_uts = float(input("Masukkan nilai UTS: "))
nilai_uas = float(input("Masukkan nilai UAS: "))

# Menghitung nilai akhir dan menentukan predikatnya dengan memanggil fungsi dari modul nilai.
nilai_akhir = hitung_nilai_akhir(nilai_tugas, nilai_uts, nilai_uas)
predikat = tentukan_predikat(nilai_akhir)

# Menampilkan ringkasan hasil rekap nilai menggunakan fungsi dari modul pesan.
cetak_hasil(nama, nilai_akhir, predikat)
