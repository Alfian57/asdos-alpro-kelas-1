"""Program daftar nama mahasiswa sederhana menggunakan file teks."""


def cetak_menu():
    # Tampilkan pilihan menu yang bisa dipilih pengguna.
    print("\n1. Tampilkan nama")
    print("2. Tambahkan nama")
    print("3. Keluar")

def tampilkan_nama():
    # Mode "r" digunakan untuk membaca isi file mahasiswa.txt.
    with open("mahasiswa.txt", "r") as file:
        # readlines() membaca seluruh baris di dalam file ke dalam list.
        list_mahasiswa = file.readlines()
        # Setiap baris berisi satu nama; strip() menghapus karakter baris baru.
        for mahasiswa in list_mahasiswa:
            print(mahasiswa.strip())

def tambahkan_nama(nama):
    # Mode "a" menambahkan data ke akhir file tanpa menghapus isi sebelumnya.
    with open("mahasiswa.txt", "a") as file:
        # Karakter \n memastikan nama berikutnya ditulis pada baris baru.
        file.write(f"{nama}\n")

# Perulangan menu terus berjalan sampai pengguna memilih untuk keluar.
while True:
    cetak_menu()
    menu = input("Masukan menu [1-3] : ")

    # Menu 1: membaca dan menampilkan seluruh nama mahasiswa dari file.
    if menu == "1":
        tampilkan_nama()

    # Menu 2: meminta nama baru dari pengguna lalu menyimpannya ke file.
    elif menu == "2":
        nama_baru = input("Masukan nama baru : ")
        tambahkan_nama(nama_baru)

    # Menu 3: menghentikan perulangan dengan break untuk keluar dari program.
    elif menu == "3":
        break

    # Tangani masukan selain pilihan menu yang tersedia.
    else:
        print("\nPilihan tidak valid")