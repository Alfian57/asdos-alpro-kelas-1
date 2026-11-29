# Program konversi suhu interaktif dengan pendekatan modular.
# Fungsi tampilan diambil dari modul pesan.py dan rumus konversi dari konversi_suhu.py.

# Mengimpor fungsi menu dan pesan kesalahan dari modul pesan.
from pesan import cetak_menu, cetak_pesan_kesalahan

# Mengimpor beberapa fungsi konversi sekaligus dengan tanda kurung agar penulisan lebih rapi.
from konversi_suhu import (
    celsius_ke_fahrenheit,
    fahrenheit_ke_celsius,
    celsius_ke_kelvin,
    kelvin_ke_celsius,
)


# Perulangan utama program terus berjalan hingga pengguna memilih keluar (menu 5).
while True:
    cetak_menu()
    menu = input("Pilih konversi suhu [1-5]: ")

    # Menu 1: Konversi suhu dari Celsius ke Fahrenheit.
    if menu == "1":
        suhu = float(input("Masukkan suhu dalam Celsius: "))
        hasil = celsius_ke_fahrenheit(suhu)
        # Format :g menghilangkan nol desimal yang tidak perlu, sedangkan :.2f menampilkan 2 angka desimal.
        print(f"{suhu:g} °C = {hasil:.2f} °F")

    # Menu 2: Konversi suhu dari Fahrenheit ke Celsius.
    elif menu == "2":
        suhu = float(input("Masukkan suhu dalam Fahrenheit: "))
        hasil = fahrenheit_ke_celsius(suhu)
        print(f"{suhu:g} °F = {hasil:.2f} °C")

    # Menu 3: Konversi suhu dari Celsius ke Kelvin.
    elif menu == "3":
        suhu = float(input("Masukkan suhu dalam Celsius: "))
        hasil = celsius_ke_kelvin(suhu)
        print(f"{suhu:g} °C = {hasil:.2f} K")

    # Menu 4: Konversi suhu dari Kelvin ke Celsius.
    elif menu == "4":
        suhu = float(input("Masukkan suhu dalam Kelvin: "))
        hasil = kelvin_ke_celsius(suhu)
        print(f"{suhu:g} K = {hasil:.2f} °C")

    # Menu 5: Menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "5":
        break

    # Menampilkan pesan kesalahan dari modul pesan jika pilihan menu tidak valid.
    else:
        cetak_pesan_kesalahan()
