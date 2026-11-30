# Logical error: program berjalan, tetapi hasilnya tidak sesuai tujuan.
# Error yang terjadi ketika salah menuliskan logika/algoritma
# Sulit dideteksi karena tidak selalu membuat program berhenti.
# Pengujian dengan hasil yang diharapkan dapat membantu menemukannya.

# Fungsi ini seharusnya menghitung luas persegi panjang.
def luas_persegi_panjang(panjang, lebar):
    # Kesalahan logika: luas dihitung dengan penjumlahan, bukan perkalian.
    return panjang + lebar

# Perbandingan berikut menjadi pengujian sederhana terhadap hasil fungsi.
print(luas_persegi_panjang(12, 10) == 120)
print(luas_persegi_panjang(15, 5) == 75)
