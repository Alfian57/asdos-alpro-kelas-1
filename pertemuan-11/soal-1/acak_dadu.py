"""Program mengacak dadu sederhana menggunakan library bawaan random."""

# Mengimpor library random untuk menghasilkan angka acak.
import random


def cetak_menu():
    # Tampilkan pilihan menu yang bisa dipilih pengguna.
    print("\nProgram Acak Dadu")
    print("1. Lempar dadu")
    print("2. Keluar")


def lempar_dadu():
    # random.randint(1, 6) menghasilkan bilangan bulat acak dari 1 sampai 6.
    hasil = random.randint(1, 6)
    return hasil


# Perulangan menu terus berjalan sampai pengguna memilih untuk keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: memanggil fungsi lempar_dadu() dan menampilkan hasilnya.
    if menu == "1":
        angka_dadu = lempar_dadu()
        print(f"Hasil lemparan dadu: {angka_dadu}")

    # Menu 2: menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "2":
        print("Program selesai.")
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("Pilihan tidak valid. Pilih menu 1 atau 2.")
