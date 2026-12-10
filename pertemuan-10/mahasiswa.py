def cetak_menu():
    print("\n1. Tampilkan nama")
    print("2. Tambahkan nama")
    print("3. Keluar")

def tampilkan_nama():
    with open("mahasiswa.txt", "r") as file:
        list_mahasiswa = file.readlines()
        for mahasiswa in list_mahasiswa:
            print(mahasiswa.strip())

def tambahkan_nama(nama):
    with open("mahasiswa.txt", "a") as file:
        file.write(f"{nama}\n")

while True:
    cetak_menu()
    menu = input("Masukan menu [1-3] : ")

    if menu == "1":
        tampilkan_nama()

    elif menu == "2":
        nama_baru = input("Masukan nama baru : ")
        tambahkan_nama(nama_baru)

    elif menu == "3":
        break

    else:
        print("\nPilihan tidak valid")