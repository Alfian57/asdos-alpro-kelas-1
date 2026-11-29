# Modul buku menyimpan data awal daftar buku dan fungsi-fungsi pengelolaannya.

# Inisialisasi list berisi judul buku awal.
daftar_buku = [
    "Algoritma dan Pemrograman",
    "Dasar-Dasar Python",
    "Struktur Data",
]


# Fungsi untuk menampilkan seluruh judul buku di dalam list.
def tampilkan_daftar_buku(daftar_buku):
    print("\nDaftar buku:")

    # Jika list kosong, tampilkan pesan lalu hentikan eksekusi fungsi dengan return.
    if not daftar_buku:
        print("Belum ada buku.")
        return

    # Menampilkan setiap judul buku satu per satu menggunakan perulangan for.
    for judul in daftar_buku:
        print(judul)


# Fungsi untuk menambahkan judul buku baru ke akhir list menggunakan append().
def tambah_buku(daftar_buku, judul):
    daftar_buku.append(judul)


# Fungsi untuk menghapus judul buku dari list dan mengembalikan status hasilnya.
def hapus_buku(daftar_buku, judul):
    # Mengembalikan None sebagai penanda jika judul buku tidak ditemukan dalam list.
    if judul not in daftar_buku:
        return None

    # Menghapus judul buku menggunakan remove() lalu mengembalikan judul yang dihapus.
    daftar_buku.remove(judul)
    return judul
