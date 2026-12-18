"""Program pencatatan pesanan jasa cuci sepatu kampus."""

import random
from pathlib import Path

from cuci_sepatu import hitung_biaya
import pesan


FILE_PESANAN = Path(__file__).with_name("pesanan.txt")


def format_rupiah(nominal):
    """Mengubah angka menjadi format rupiah dengan pemisah ribuan titik."""
    return f"Rp{nominal:,}".replace(",", ".")


def baca_pesanan():
    """Membaca pesanan dari file; file yang belum tersedia berarti data kosong."""
    daftar_pesanan = []

    try:
        with FILE_PESANAN.open("r", encoding="utf-8") as file:
            for baris in file:
                data = baris.strip()
                if not data:
                    continue

                try:
                    kode, nama, jenis, jumlah, total = data.split("|")
                    daftar_pesanan.append(
                        {
                            "kode": kode,
                            "nama": nama,
                            "jenis": jenis,
                            "jumlah": int(jumlah),
                            "total": int(total),
                        }
                    )
                except ValueError:
                    print(f"Peringatan: baris pesanan tidak valid dilewati: {data}")
    except FileNotFoundError:
        # File akan dibuat saat pesanan pertama disimpan.
        pass

    return daftar_pesanan


def simpan_pesanan(daftar_pesanan):
    """Menyimpan seluruh pesanan dalam format satu pesanan per baris."""
    with FILE_PESANAN.open("w", encoding="utf-8") as file:
        for pesanan_baru in daftar_pesanan:
            baris = (
                f"{pesanan_baru['kode']}|{pesanan_baru['nama']}|"
                f"{pesanan_baru['jenis']}|{pesanan_baru['jumlah']}|"
                f"{pesanan_baru['total']}\n"
            )
            file.write(baris)


def buat_kode_nota(daftar_pesanan):
    """Membuat kode nota acak yang belum dipakai."""
    kode_terpakai = {pesanan_baru["kode"] for pesanan_baru in daftar_pesanan}
    while True:
        kode = f"CSP-{random.randint(1000, 9999)}"
        if kode not in kode_terpakai:
            return kode


def tambah_pesanan(daftar_pesanan):
    """Meminta data pelanggan, menghitung biaya, lalu menyimpan pesanan."""
    nama = input("Nama pelanggan: ").strip()
    if not nama:
        print("Nama pelanggan tidak boleh kosong.")
        return
    if "|" in nama:
        print("Nama pelanggan tidak boleh mengandung tanda |.")
        return

    jenis_input = input("Jenis layanan (Reguler/Express): ").strip().lower()
    jenis_layanan = {
        "reguler": "Reguler",
        "express": "Express",
    }.get(jenis_input)
    if jenis_layanan is None:
        print("Jenis layanan harus Reguler atau Express.")
        return

    try:
        jumlah_pasangan = int(input("Jumlah pasang sepatu: "))
    except ValueError:
        print("Jumlah pasang harus berupa bilangan bulat.")
        return

    if jumlah_pasangan <= 0:
        print("Jumlah pasang harus minimal 1.")
        return

    subtotal, diskon, total = hitung_biaya(jenis_layanan, jumlah_pasangan)
    kode = buat_kode_nota(daftar_pesanan)
    pesanan_baru = {
        "kode": kode,
        "nama": nama,
        "jenis": jenis_layanan,
        "jumlah": jumlah_pasangan,
        "subtotal": subtotal,
        "diskon": diskon,
        "total": total,
    }
    daftar_pesanan.append(pesanan_baru)
    simpan_pesanan(daftar_pesanan)

    print("\nPesanan berhasil dicatat.")
    print(f"Kode nota       : {kode}")
    print(f"Nama pelanggan  : {nama}")
    print(f"Jenis layanan   : {jenis_layanan}")
    print(f"Jumlah pasangan : {jumlah_pasangan}")
    print(f"Subtotal        : {format_rupiah(subtotal)}")
    print(f"Diskon          : {format_rupiah(diskon)}")
    print(f"Total bayar     : {format_rupiah(total)}")


def lihat_daftar_pesanan(daftar_pesanan):
    """Menampilkan seluruh pesanan beserta rekap pendapatan."""
    if not daftar_pesanan:
        pesan.tampilkan_pesan_belum_ada_pesanan()
        return

    print("\n========== DAFTAR PESANAN ==========")
    total_pendapatan = 0
    for nomor, pesanan_baru in enumerate(daftar_pesanan, start=1):
        print(f"{nomor}. Kode nota       : {pesanan_baru['kode']}")
        print(f"   Nama pelanggan  : {pesanan_baru['nama']}")
        print(f"   Jenis layanan   : {pesanan_baru['jenis']}")
        print(f"   Jumlah pasangan : {pesanan_baru['jumlah']}")
        print(f"   Total bayar     : {format_rupiah(pesanan_baru['total'])}")
        total_pendapatan += pesanan_baru["total"]

    print("------------------------------------")
    print(f"Jumlah pesanan   : {len(daftar_pesanan)}")
    print(f"Total pendapatan : {format_rupiah(total_pendapatan)}")


def undi_pemenang(daftar_pesanan):
    """Memilih satu pesanan secara acak sebagai pemenang voucher."""
    if not daftar_pesanan:
        pesan.tampilkan_pesan_belum_ada_peserta()
        return

    pemenang = random.choice(daftar_pesanan)
    print("\nSelamat kepada pemenang voucher gratis cuci sepatu!")
    print(f"Kode nota : {pemenang['kode']}")
    print(f"Nama      : {pemenang['nama']}")
    print("Voucher berlaku untuk satu pasang sepatu pada transaksi berikutnya.")


def main():
    daftar_pesanan = baca_pesanan()

    while True:
        print("\n===== JASA CUCI SEPATU KAMPUS =====")
        print("1. Tambah Pesanan")
        print("2. Lihat Daftar Pesanan")
        print("3. Undi Gratis Cuci Sepatu")
        print("4. Keluar")

        try:
            pilihan = int(input("Pilih menu (1-4): "))
        except ValueError:
            print("Pilihan menu harus berupa angka 1 sampai 4.")
            continue

        if pilihan == 1:
            tambah_pesanan(daftar_pesanan)
        elif pilihan == 2:
            lihat_daftar_pesanan(daftar_pesanan)
        elif pilihan == 3:
            undi_pemenang(daftar_pesanan)
        elif pilihan == 4:
            pesan.tampilkan_pesan_penutup()
            break
        else:
            print("Pilihan tidak tersedia. Silakan pilih 1 sampai 4.")


if __name__ == "__main__":
    main()
