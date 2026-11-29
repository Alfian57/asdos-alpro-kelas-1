# Program manajemen buku modular menggunakan list, fungsi, dan pemisahan modul.
# Data dan operasi buku dipisahkan ke modul buku.py, sedangkan tampilan menu ke modul pesan.py.

# Mengimpor variabel list serta fungsi-fungsi yang dibutuhkan dari modul buku dan pesan.
from buku import daftar_buku, tampilkan_daftar_buku, tambah_buku, hapus_buku
from pesan import cetak_menu, cetak_pesan_kesalahan


# Perulangan utama program terus berjalan hingga pengguna memilih menu keluar (4).
while True:
    cetak_menu()
    menu = input("Pilih menu [1-4]: ")

    # Menu 1: Menampilkan seluruh daftar buku yang tersimpan.
    if menu == "1":
        tampilkan_daftar_buku(daftar_buku)

    # Menu 2: Meminta input judul baru lalu menambahkannya ke daftar_buku.
    elif menu == "2":
        judul = input("Masukkan judul buku baru: ")

        tambah_buku(daftar_buku, judul)
        print(f'Buku "{judul}" berhasil ditambahkan.')

    # Menu 3: Menampilkan daftar buku, meminta judul yang dihapus, dan mengecek hasilnya.
    elif menu == "3":
        tampilkan_daftar_buku(daftar_buku)
        judul_input = input("Masukkan nama buku yang akan dihapus: ")
        judul_dihapus = hapus_buku(daftar_buku, judul_input)

        # Jika fungsi hapus_buku mengembalikan None, buku tidak ada di dalam list.
        if judul_dihapus is None:
            print(f'Buku "{judul_input}" tidak ditemukan.')
        else:
            print(f'Buku "{judul_dihapus}" berhasil dihapus.')

    # Menu 4: Menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "4":
        break

    # Menampilkan pesan kesalahan jika input tidak sesuai dengan pilihan menu.
    else:
        cetak_pesan_kesalahan()
