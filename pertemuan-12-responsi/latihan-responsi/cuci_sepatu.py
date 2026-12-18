"""Fungsi perhitungan biaya layanan cuci sepatu."""


HARGA_LAYANAN = {
    "Reguler": 7000,
    "Express": 12000,
}


def hitung_biaya(jenis_layanan, jumlah_pasangan):
    """Mengembalikan subtotal, diskon, dan total biaya pesanan."""
    jenis_normal = jenis_layanan.strip().capitalize()

    if jenis_normal not in HARGA_LAYANAN:
        raise ValueError("Jenis layanan harus Reguler atau Express.")
    if jumlah_pasangan < 1:
        raise ValueError("Jumlah pasangan harus minimal 1.")

    subtotal = HARGA_LAYANAN[jenis_normal] * jumlah_pasangan
    if jumlah_pasangan >= 4:
        diskon = int(subtotal * 0.15)
    else:
        diskon = 0

    total = subtotal - diskon
    return subtotal, diskon, total
