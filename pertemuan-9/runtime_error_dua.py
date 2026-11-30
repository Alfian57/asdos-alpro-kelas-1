# Blok try berisi input dan operasi pembagian yang dapat memunculkan error.
try:
    angka_pertama = int(input("Masukan angka pertama : "))
    angka_kedua = int(input("Masukan angka kedua : "))
    # Pembagian dengan angka kedua bernilai 0 akan menimbulkan ZeroDivisionError.
    hasil_pembagian = angka_pertama / angka_kedua
# Tangani input yang gagal dikonversi menjadi bilangan bulat.
except ValueError:
    print("Harus diisi angka")
# Tangani pembagian dengan nol secara terpisah.
except ZeroDivisionError:
    print("Angka kedua tidak boleh 0")
# finally selalu dijalankan, baik operasi berhasil maupun terjadi error.
finally:
    print("Try Except Selesai")
