# Modul pesan berisi fungsi untuk menampilkan menu dan pesan kesalahan ke layar.


# Fungsi untuk menampilkan daftar pilihan bangun datar.
def cetak_menu():
    print("\n1. Persegi")
    print("2. Persegi Panjang")
    print("3. Lingkaran")
    print("4. Keluar")


# Fungsi untuk menampilkan pesan peringatan saat pilihan menu tidak sesuai.
def cetak_pesan_kesalahan():
    print("\n================")
    print("Menu tidak valid")
    print("================")