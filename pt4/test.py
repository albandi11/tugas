# Program menghitung gaji salesman

# Input
produk_terjual = int(input("Masukkan jumlah produk terjual: "))
harga_satuan = float(input("Masukkan harga satuan produk: "))

# Gaji pokok
gaji_pokok = 5000000

# Hitung omset penjualan
omset = produk_terjual * harga_satuan

# Tentukan bonus berdasarkan jumlah produk
if produk_terjual > 100:
    bonus = 0.20 * omset
else:
    bonus = 0.10 * omset

# Total gaji
total_gaji = gaji_pokok + bonus

# Tampilkan hasil
print("\n=== HASIL PERHITUNGAN GAJI SALESMAN ===")
print("Omset Penjualan : Rp",int (omset))
print("Bonus           : Rp",int (bonus))
print("Total Gaji      : Rp",int (total_gaji))