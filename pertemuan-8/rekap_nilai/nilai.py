# Modul nilai berisi fungsi-fungsi perhitungan nilai akhir dan penentuan predikat mahasiswa.


# Fungsi untuk menghitung rata-rata nilai dari tugas, UTS, dan UAS.
def hitung_nilai_akhir(nilai_tugas, nilai_uts, nilai_uas):
    return (nilai_tugas + nilai_uts + nilai_uas) / 3


# Fungsi untuk menentukan predikat huruf berdasarkan rentang nilai akhir.
def tentukan_predikat(nilai_akhir):
    # Urutan pengecekan dimulai dari batas tertinggi agar percabangan bekerja dengan tepat.
    if nilai_akhir >= 81:
        return "A"
    elif nilai_akhir >= 61:
        return "B"
    elif nilai_akhir >= 41:
        return "C"
    else:
        return "D"
