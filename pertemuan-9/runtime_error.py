# Runtime error adalah error yang muncul ketika program sedang dijalankan.

try:
    # int() dapat menimbulkan ValueError jika masukan bukan bilangan bulat.
    sisi = int(input("Masukan panjang sisi : "))
    luas = sisi * sisi
    print(f"Luas persegi adalah {luas}")
# Exception menangkap berbagai jenis error; pesan umum ditampilkan jika terjadi error.
except Exception:
    print("Terjadi error")


# Baris ini dijalankan setelah blok try-except selesai.
print("Selesai")
