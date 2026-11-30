# List menyimpan nilai yang berhasil dikonversi menjadi bilangan bulat.
daftar_nilai = []
# Penghitung jumlah respons valid dipakai untuk menghitung rata-rata.
jumlah_respons = 0

# Terus minta nilai sampai pengguna mengetik kata "selesai".
while True:
    masukan = input(
        "Masukkan nilai kepuasan (ketik 'selesai' untuk berhenti): "
    )

    if masukan == "selesai":
        break

    try:
        # Jika konversi berhasil, simpan nilai dan tambah jumlah respons valid.
        nilai = int(masukan)
        daftar_nilai.append(nilai)
        jumlah_respons = jumlah_respons + 1
        print("Respons berhasil disimpan.")
    # Input non-bilangan bulat tidak disimpan; perulangan meminta input lagi.
    except ValueError:
        print("Input harus berupa bilangan bulat.")


# Hindari pembagian dengan nol jika tidak ada respons valid.
if jumlah_respons == 0:
    print("Belum ada respons yang valid.")
else:
    # Jumlahkan semua nilai dalam list sebelum menghitung rata-ratanya.
    total_nilai = 0
    for nilai in daftar_nilai:
        total_nilai = total_nilai + nilai

    # Format :.2f menampilkan rata-rata dengan dua angka di belakang koma.
    rata_rata = total_nilai / jumlah_respons
    print(f"Jumlah respons valid: {jumlah_respons}")
    print(f"Rata-rata kepuasan: {rata_rata:.2f}")
