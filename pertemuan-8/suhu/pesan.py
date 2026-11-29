# Modul pesan berisi fungsi untuk menampilkan menu konversi suhu dan pesan kesalahan.


# Fungsi untuk menampilkan daftar opsi konversi suhu yang tersedia.
def cetak_menu():
    print("\n1. Celsius ke Fahrenheit")
    print("2. Fahrenheit ke Celsius")
    print("3. Celsius ke Kelvin")
    print("4. Kelvin ke Celsius")
    print("5. Keluar")


# Fungsi untuk menampilkan pesan peringatan saat pilihan menu tidak valid.
def cetak_pesan_kesalahan():
    print("\n================")
    print("Menu tidak valid")
    print("================")
