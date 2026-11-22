# ==============================================================================
# RESPONSI PRAKTIKUM ALGORITMA & PEMROGRAMAN
# Studi Kasus : Sistem Kasir (Point of Sales) "Kopi Kampus"
# ==============================================================================

# ------------------------------------------------------------------------------
# 10. [12 Poin] Pembuatan Fungsi & Logika Diskon Bertingkat (def & Operator Logika)
# 11. [7 Poin] Pengembalian Nilai Fungsi (return)
# ------------------------------------------------------------------------------
def hitung_diskon(total_kotor, status_member):
    """
    Menghitung nominal potongan harga berdasarkan status keanggotaan dan total belanja kotor.
    - Member ('Y' / 'y'):
        * total_kotor >= 100.000 -> diskon 15% (0.15 * total_kotor)
        * total_kotor < 100.000  -> diskon 10% (0.10 * total_kotor)
    - Bukan Member ('T' / 't'):
        * total_kotor >= 150.000 -> diskon 5% (0.05 * total_kotor)
        * total_kotor < 150.000  -> diskon 0% (0)
    """
    if status_member == "Y" or status_member == "y":
        if total_kotor >= 100000:
            potongan = 0.15 * total_kotor
        else:
            potongan = 0.10 * total_kotor
    elif status_member == "T" or status_member == "t":
        if total_kotor >= 150000:
            potongan = 0.05 * total_kotor
        else:
            potongan = 0
    else:
        potongan = 0

    # Mengembalikan nominal potongan harga menggunakan return
    return potongan


# ------------------------------------------------------------------------------
# 13. [5 Poin] Definisi Fungsi Prosedur Cetak Struk (def cetak_struk)
# 14. [10 Poin] Iterasi Daftar Pesanan Menggunakan Perulangan for di Dalam Struk
# ------------------------------------------------------------------------------
def cetak_struk(
    nama_pelanggan,
    status_member,
    list_pesanan,
    list_subtotal,
    total_kotor,
    diskon,
    total_bersih,
):
    """
    Prosedur untuk mencetak struk transaksi ke layar secara rapi.
    Menerima parameter lengkap data transaksi pelanggan dan daftar item pesanan.
    """
    print("\n========================================")
    print("            STRUK TRANSAKSI             ")
    print("              KOPI KAMPUS               ")
    print("========================================")
    print(f"Nama Pelanggan : {nama_pelanggan}")

    # Menentukan teks status member untuk tampilan struk
    if status_member == "Y" or status_member == "y":
        keterangan_member = "Member (Y)"
    else:
        keterangan_member = "Bukan Member (T)"
    print(f"Status Member  : {keterangan_member}")
    print("----------------------------------------")
    print("Daftar Pesanan :")

    # Menggunakan perulangan for untuk membaca dan mencetak seluruh item pesanan & subtotalnya
    for i in range(len(list_pesanan)):
        print(f" {i + 1}. {list_pesanan[i]:<20} : Rp{list_subtotal[i]}")

    print("----------------------------------------")
    print(f"Total Kotor    : Rp{total_kotor}")
    print(f"Diskon         : Rp{diskon}")
    print(f"Total Bersih   : Rp{total_bersih}")
    print("========================================")
    print("   Terima kasih atas kunjungan Anda!    ")
    print("========================================\n")


# ------------------------------------------------------------------------------
# 1. [4 Poin] Inisialisasi List Keranjang Belanja
# ------------------------------------------------------------------------------
list_pesanan = []
list_subtotal = []


# ------------------------------------------------------------------------------
# 2. [7 Poin] Perulangan Menu Utama Sistem (while) & Input Opsi Sistem
# 3. [6 Poin] Percabangan Opsi Menu Utama Sistem (if - elif - else)
# ------------------------------------------------------------------------------
while True:
    print("\n==============================")
    print("   SISTEM KASIR KOPI KAMPUS   ")
    print("==============================")
    print("[1] Tambah Pesanan")
    print("[2] Cetak Struk")
    print("[3] Keluar")

    opsi = input("Pilih opsi sistem (1/2/3): ")

    # --------------------------------------------------------------------------
    # Opsi 1: Tambah Pesanan (Nomor 4 s.d. 7)
    # --------------------------------------------------------------------------
    if opsi == "1":
        # 4. [9 Poin] Input Nama Menu & Harga Satuan
        nama_menu = input("\nMasukkan nama menu: ")
        harga_satuan = int(input("Masukkan harga satuan (Rp): "))

        # 5. [5 Poin] Input Jumlah Porsi Pesanan (Type Casting int)
        jumlah_porsi = int(input("Masukkan jumlah porsi: "))

        # 6. [5 Poin] Perhitungan Subtotal Harga Item (Operator Aritmatika *)
        subtotal = harga_satuan * jumlah_porsi

        # 7. [10 Poin] Penyimpanan ke List Menggunakan Method .append()
        list_pesanan.append(nama_menu)
        list_subtotal.append(subtotal)

        print(f"-> Berhasil menambahkan '{nama_menu}' (Subtotal: Rp{subtotal})")

    # --------------------------------------------------------------------------
    # Opsi 2: Cetak Struk (Nomor 8 s.d. 15)
    # --------------------------------------------------------------------------
    elif opsi == "2":
        # 8. [5 Poin] Input Data Transaksi Pelanggan
        nama_pelanggan = input("\nMasukkan Nama Pelanggan: ")
        status_member = input("Status Kartu Member (Y/T): ")

        # 9. [5 Poin] Akumulasi Total Belanja Kotor dari List
        total_kotor = sum(list_subtotal)

        # 10 & 11. [7 Poin] Pemanggilan Fungsi Diskon & Simpan ke Variabel diskon
        diskon = hitung_diskon(total_kotor, status_member)

        # 12. [5 Poin] Perhitungan Total Bayar Bersih
        total_bersih = total_kotor - diskon

        # 13, 14, 15. [5 Poin] Pemanggilan Fungsi Struk & Pengakhiran Transaksi
        cetak_struk(
            nama_pelanggan,
            status_member,
            list_pesanan,
            list_subtotal,
            total_kotor,
            diskon,
            total_bersih,
        )

        # Menghentikan perulangan utama (break) untuk mengakhiri transaksi kasir
        break

    # --------------------------------------------------------------------------
    # Opsi 3: Keluar dari Program
    # --------------------------------------------------------------------------
    elif opsi == "3":
        print("\nTerima kasih. Program kasir Kopi Kampus dihentikan.")
        break

    # --------------------------------------------------------------------------
    # Blok Else: Opsi Sistem Tidak Valid
    # --------------------------------------------------------------------------
    else:
        print("\n[PERINGATAN] Opsi sistem tidak valid. Silakan pilih 1, 2, atau 3.")
