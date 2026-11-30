"""Program pencarian peserta workshop berdasarkan nomor urut."""


# Data peserta disimpan dalam list; indeks list dimulai dari 0.
daftar_peserta = ["Hezy", "Dhuhri", "Rusli"]


def cari_peserta(nomor_urut):
    try:
        # Konversi input teks menjadi bilangan bulat sebelum dipakai sebagai nomor urut.
        nomor_urut = int(nomor_urut)

        # Nomor urut untuk pengguna dimulai dari 1, bukan 0.
        if nomor_urut < 1:
            print("Nomor urut peserta dimulai dari 1.")
        else:
            # Kurangi 1 agar nomor urut sesuai dengan indeks list.
            nama_peserta = daftar_peserta[nomor_urut - 1]
            print(f"Peserta nomor {nomor_urut}: {nama_peserta}")
    # ValueError muncul jika input nomor urut bukan bilangan bulat.
    except ValueError:
        print("Nomor urut harus berupa bilangan bulat.")
    # IndexError muncul jika nomor urut melebihi jumlah peserta.
    except IndexError:
        print(f"Peserta nomor {nomor_urut} tidak ditemukan.")
    # Pesan ini tetap dicetak, baik pencarian berhasil maupun terjadi error.
    finally:
        print("Pencarian peserta selesai.")


# Perulangan menu menjaga program tetap berjalan sampai pengguna memilih keluar.
while True:
    print("\nProgram Pencarian Peserta Workshop")
    print("1. Cari peserta")
    print("2. Keluar")
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: tampilkan semua peserta, lalu minta nomor peserta yang dicari.
    if menu == "1":
        print("\nDaftar peserta:")
        nomor = 1
        # Tampilkan nomor urut yang dimulai dari 1 untuk setiap nama.
        for nama in daftar_peserta:
            print(f"{nomor}. {nama}")
            nomor = nomor + 1

        nomor = input("Masukkan nomor urut peserta [1-3]: ")
        cari_peserta(nomor)
    # Menu 2: keluar dari perulangan utama.
    elif menu == "2":
        print("Program selesai.")
        break
    # Tangani pilihan menu selain 1 atau 2.
    else:
        print("Menu tidak valid. Pilih 1 atau 2.")
