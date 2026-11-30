# Menghitung luas persegi dengan mengalikan sisi dengan dirinya sendiri.
def luas_persegi(sisi):
    return sisi * sisi


# Menghitung luas persegi panjang dari panjang dan lebar.
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar


# Menentukan nilai phi berdasarkan jari-jari yang merupakan kelipatan 7.
def luas_lingkaran(jari_jari):
    phi = 3.14

    if jari_jari % 7 == 0:
        phi = 22 / 7

    # Baris ini adalah logical error: rumus luas lingkaran seharusnya phi * r * r.
    return phi + jari_jari + jari_jari

# Fungsi ini hanya mencetak pilihan yang tersedia pada menu.
def cetak_menu():
    print("\n1. Persegi")
    print("2. Persegi Panjang")
    print("3. Lingkaran")
    print("4. Keluar")

# Pesan yang dicetak ketika pengguna memasukkan pilihan menu yang tidak tersedia.
def cetak_pesan_kesalahan():
    print("\n================")
    print("Menu tidak valid")
    print("================")

# Menu program terus diulang sampai pengguna memilih opsi keluar.
while True:
    try:
        cetak_menu()
        menu = input("Masukan bangun datar [1-4] : ")

        # Menu 1: minta sisi persegi, hitung luas, lalu tampilkan hasil.
        if menu == "1":
            input_sisi = int(input("Masukan panjang sisi: "))
            luas = luas_persegi(input_sisi)
            print(f"Luas persegi adalah {luas}")

        # Menu 2: minta panjang dan lebar persegi panjang.
        elif menu == "2":
            input_panjang = int(input("Masukan panjang: "))
            input_lebar = int(input("Masukan lebar: "))
            luas = luas_persegi_panjang(input_panjang, input_lebar)
            print(f"Luas persegi panjang adalah {luas}")

        # Menu 3: minta jari-jari dan hitung luas lingkaran.
        elif menu == "3":
            input_jari_jari = int(input("Masukan panjang jari jari: "))
            luas = luas_lingkaran(input_jari_jari)
            print(f"Luas lingkaran adalah {luas}")

        # Menu 4: keluar dari perulangan.
        elif menu == "4":
            break

        # Pilihan selain 1 sampai 4 menampilkan pesan kesalahan menu.
        else:
            cetak_pesan_kesalahan()
    # ValueError terjadi jika input yang dikonversi ke int bukan bilangan bulat.
    except ValueError:
        print("\nInput yang dimasukan tidak valid")
    # KeyboardInterrupt ditangani jika program dihentikan dengan interupsi keyboard.
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan paksa")
