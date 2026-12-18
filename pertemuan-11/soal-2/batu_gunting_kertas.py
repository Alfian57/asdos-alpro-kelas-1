"""Permainan Batu Gunting Kertas melawan komputer."""

import random


PILIHAN = ["batu", "gunting", "kertas"]


def cetak_menu():
    """Menampilkan menu utama permainan."""
    print("\nPermainan Batu Gunting Kertas")
    print("1. Mulai bermain")
    print("2. Keluar")


def tentukan_pemenang(pemain, komputer):
    """Mengembalikan hasil permainan dari sudut pandang pemain."""
    if pemain == komputer:
        return "Seri"

    pemain_menang = (
        (pemain == "batu" and komputer == "gunting")
        or (pemain == "gunting" and komputer == "kertas")
        or (pemain == "kertas" and komputer == "batu")
    )
    if pemain_menang:
        return "Menang"
    return "Kalah"


def main():
    while True:
        cetak_menu()
        menu = input("Pilih menu [1-2]: ").strip()

        if menu == "1":
            pemain = input("Pilih batu, gunting, atau kertas: ").strip().lower()
            if pemain not in PILIHAN:
                print("Pilihan tidak valid. Masukkan batu, gunting, atau kertas.")
                continue

            komputer = random.choice(PILIHAN)
            hasil = tentukan_pemenang(pemain, komputer)
            print(f"Pilihan pemain  : {pemain}")
            print(f"Pilihan komputer: {komputer}")
            print(f"Hasil permainan: {hasil}")

        elif menu == "2":
            print("Program selesai.")
            break

        else:
            print("Pilihan menu tidak valid. Pilih menu 1 atau 2.")


if __name__ == "__main__":
    main()
