# Modul pesan berisi fungsi untuk menampilkan menu dan pesan kesalahan ke layar.


# Fungsi untuk menampilkan pilihan menu manajemen buku.
def cetak_menu():
    print("\n1. Lihat daftar buku")
    print("2. Tambah buku")
    print("3. Hapus buku")
    print("4. Keluar")


# Fungsi untuk menampilkan pesan peringatan saat pilihan menu tidak valid.
def cetak_pesan_kesalahan():
    print("\n================")
    print("Menu tidak valid")
    print("================")
