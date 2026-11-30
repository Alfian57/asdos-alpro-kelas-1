# Fungsi mengembalikan hasil pembagian biaya total dengan jumlah peserta.
def hitung_biaya_per_orang(total_biaya, jumlah_peserta):
    return total_biaya / jumlah_peserta


# Menu utama diulang sampai pengguna memilih menu keluar.
while True:
    print("\nProgram Pembagi Biaya Kegiatan Kelas")
    print("1. Hitung biaya per orang")
    print("2. Keluar")
    menu = input("Pilih menu [1-2]: ")

    # Menu 1: meminta data, menghitung biaya per orang, dan menangani error.
    if menu == "1":
        try:
            # int() memastikan kedua masukan berupa bilangan bulat.
            total_biaya = int(input("Masukkan total biaya kegiatan: Rp "))
            jumlah_peserta = int(input("Masukkan jumlah peserta: "))
            biaya_per_orang = hitung_biaya_per_orang(total_biaya, jumlah_peserta)
        # ValueError terjadi jika salah satu masukan bukan bilangan bulat.
        except ValueError:
            print("Input harus berupa bilangan bulat.")
        # ZeroDivisionError terjadi jika jumlah peserta bernilai 0.
        except ZeroDivisionError:
            print("Jumlah peserta tidak boleh 0.")
        # Blok finally selalu dijalankan setelah percobaan perhitungan.
        finally:
            print("Percobaan perhitungan selesai.")

    # Menu 2: menghentikan perulangan dan mengakhiri program.
    elif menu == "2":
        print("Program selesai.")
        break

    # Pilihan selain 1 dan 2 dianggap tidak valid.
    else:
        print("Menu tidak valid. Pilih 1 atau 2.")
