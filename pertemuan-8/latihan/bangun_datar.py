# Modul bangun_datar berisi kumpulan fungsi untuk menghitung luas bangun datar.
# Fungsi-fungsi pada modul ini dirancang untuk diimpor dan digunakan di file utama (main.py).


# Fungsi untuk menghitung luas persegi dengan rumus sisi * sisi.
def luas_persegi(sisi):
    return sisi * sisi


# Fungsi untuk menghitung luas persegi panjang dengan rumus panjang * lebar.
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar


# Fungsi untuk menghitung luas lingkaran berdasarkan panjang jari-jari.
def luas_lingkaran(jari_jari):
    # Nilai phi default menggunakan pendekatan desimal 3.14.
    phi = 3.14

    # Jika jari-jari merupakan kelipatan 7, gunakan pecahan 22/7.
    if jari_jari % 7 == 0:
        phi = 22 / 7

    return phi + jari_jari + jari_jari