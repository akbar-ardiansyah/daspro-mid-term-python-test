print("Akbar Ardiansyah - 260601010120")

# ===== KONSTANTA =====
BATAS_BLOK_1 = 10        # batas atas blok 1 (m3)
BATAS_BLOK_2 = 20        # batas atas blok 2 (m3)
TARIF_BLOK_1 = 3000      # tarif per m3, blok 1
TARIF_BLOK_2 = 4500      # tarif per m3, blok 2
TARIF_BLOK_3 = 6000      # tarif per m3, blok 3
BIAYA_BEBAN = 10000      # biaya beban tetap per tagihan
PERSEN_DENDA = 0.05      # denda 5%

def rupiah(angka):
    return "Rp" + f"{angka:,.0f}".replace(",", ".")

# ===== INISIALISASI REKAP =====
jumlah_pelanggan = 0
total_seluruh = 0
pakai_terbesar = -1
nomor_terbesar = ""

lagi = "ya"
while lagi == "ya":
    # --- input ---
    nomor = input("Nomor pelanggan : ")
    meter_awal = int(input("Meter awal      : "))
    meter_akhir = int(input("Meter akhir     : "))

    # validasi: meter akhir tidak boleh lebih kecil dari meter awal
    while meter_akhir < meter_awal:
        print("Kesalahan: meter akhir lebih kecil dari meter awal!")
        meter_akhir = int(input("Meter akhir (ulang): "))

    telat = input("Telat bayar (ya/tidak): ")

    # --- proses ---
    pakai = meter_akhir - meter_awal

    if pakai <= BATAS_BLOK_1:
        biaya_pakai = pakai * TARIF_BLOK_1
    elif pakai <= BATAS_BLOK_2:
        biaya_pakai = (BATAS_BLOK_1 * TARIF_BLOK_1
                       + (pakai - BATAS_BLOK_1) * TARIF_BLOK_2)
    else:
        biaya_pakai = (BATAS_BLOK_1 * TARIF_BLOK_1
                       + (BATAS_BLOK_2 - BATAS_BLOK_1) * TARIF_BLOK_2
                       + (pakai - BATAS_BLOK_2) * TARIF_BLOK_3)

    if telat == "ya":
        denda = round(PERSEN_DENDA * (biaya_pakai + BIAYA_BEBAN))
    else:
        denda = 0

    total_tagihan = biaya_pakai + BIAYA_BEBAN + denda

    # --- output per pelanggan ---
    print("--- Tagihan", nomor, "---")
    print("Pemakaian       :", pakai, "m3")
    print("Biaya pemakaian :", rupiah(biaya_pakai))
    print("Denda           :", rupiah(denda))
    print("Total tagihan   :", rupiah(total_tagihan))

    # --- update rekap ---
    jumlah_pelanggan = jumlah_pelanggan + 1
    total_seluruh = total_seluruh + total_tagihan
    if pakai > pakai_terbesar:
        pakai_terbesar = pakai
        nomor_terbesar = nomor

    lagi = input("Tambah data lagi (ya/tidak): ")

# ===== REKAP =====
print("===== REKAP =====")
print("Jumlah pelanggan          :", jumlah_pelanggan)
print("Total seluruh tagihan     :", rupiah(total_seluruh))
print("Pemakaian terbesar        :", nomor_terbesar, "(", pakai_terbesar, "m3 )")
