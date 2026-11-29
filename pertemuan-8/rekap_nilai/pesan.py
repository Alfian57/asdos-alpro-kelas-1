# Modul pesan berisi fungsi untuk menampilkan hasil rekap nilai mahasiswa ke layar.


# Fungsi untuk mencetak nama, nilai akhir (2 angka di belakang koma), dan predikat.
def cetak_hasil(nama, nilai_akhir, predikat):
    print("\nHasil Rekap Nilai")
    print(f"Nama mahasiswa: {nama}")
    # Format :.2f membatasi tampilan float menjadi 2 angka desimal di belakang koma.
    print(f"Nilai akhir: {nilai_akhir:.2f}")
    print(f"Predikat: {predikat}")
