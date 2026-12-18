"""Program daftar tugas sederhana menggunakan file teks."""

from pathlib import Path


FILE_TUGAS = Path(__file__).with_name("tugas.txt")


def cetak_menu():
    # Tampilkan pilihan yang bisa dipilih pengguna.
    print("\nProgram Daftar Tugas")
    print("1. Tampilkan tugas")
    print("2. Tambahkan tugas")
    print("3. Keluar")


def tampilkan_tugas():
    # Mode "r" digunakan untuk membaca isi file tugas.txt.
    with FILE_TUGAS.open("r", encoding="utf-8") as file:
        daftar_tugas = file.readlines()

    # Beri tahu pengguna jika file belum berisi tugas apa pun.
    if len(daftar_tugas) == 0:
        print("\nBelum ada tugas.")
        return

    print("\nDaftar tugas:")
    # Setiap baris di file berisi satu tugas; strip() menghapus karakter baris baru.
    for nomor, tugas in enumerate(daftar_tugas, start=1):
        print(f"{nomor}. {tugas.strip()}")


def tambahkan_tugas(tugas):
    # Mode "a" menambahkan tugas ke akhir file tanpa menghapus isi sebelumnya.
    with FILE_TUGAS.open("a", encoding="utf-8") as file:
        # Karakter \n memastikan tugas berikutnya ditulis pada baris baru.
        file.write(f"{tugas}\n")


# Menu terus ditampilkan sampai pengguna memilih untuk keluar.
while True:
    cetak_menu()
    menu = input("Pilih menu [1-3]: ")

    if menu == "1":
        tampilkan_tugas()

    elif menu == "2":
        tugas_baru = input("Masukkan tugas baru: ")
        tambahkan_tugas(tugas_baru)
        print("Tugas berhasil ditambahkan.")

    elif menu == "3":
        print("Program selesai.")
        break

    else:
        # Tangani masukan selain pilihan menu yang tersedia.
        print("Pilihan tidak valid. Pilih menu 1, 2, atau 3.")
