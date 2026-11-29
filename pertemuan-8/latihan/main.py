# Program utama perhitungan luas bangun datar dengan pendekatan pemrograman modular.
# Logika program dipisahkan ke modul pesan.py (tampilan) dan bangun_datar.py (perhitungan).

# Mengimpor fungsi tertentu dari modul lain menggunakan from ... import ...
# Cara lain adalah memakai 'import nama_modul', lalu memanggilnya dengan nama_modul.nama_fungsi().
# import pesan, bangun_datar
from pesan import cetak_menu, cetak_pesan_kesalahan
from bangun_datar import luas_persegi, luas_persegi_panjang, luas_lingkaran

# Perulangan utama program berjalan terus hingga pengguna memilih keluar (menu 4).
while True:
    cetak_menu()
    menu = input("Masukan bangun datar [1-3] : ")

    # Menu 1: Menghitung luas persegi menggunakan fungsi dari modul bangun_datar.
    if menu == "1":
        input_sisi = int(input("Masukan panjang sisi: "))
        luas = luas_persegi(input_sisi)
        print(f"Luas persegi adalah {luas}")

    # Menu 2: Menghitung luas persegi panjang berdasarkan panjang dan lebar input pengguna.
    elif menu == "2":
        input_panjang = int(input("Masukan panjang: "))
        input_lebar = int(input("Masukan lebar: "))
        luas = luas_persegi_panjang(input_panjang, input_lebar)
        print(f"Luas persegi panjang adalah {luas}")

    # Menu 3: Menghitung luas lingkaran berdasarkan jari-jari input pengguna.
    elif menu == "3":
        input_jari_jari = int(input("Masukan panjang jari jari: "))
        luas = luas_lingkaran(input_jari_jari)
        print(f"Luas lingkaran adalah {luas}")

    # Menu 4: Menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "4":
        break

    # Menampilkan pesan kesalahan dari modul pesan jika pilihan menu tidak valid.
    else:
        cetak_pesan_kesalahan()