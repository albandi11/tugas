pembeli=input("Input Nama Pembeli: ")
no_hp=input("Input No. Handphone:")
jurusan=input("Input Jurusan [SBY/BL/LMP]: ")
if jurusan=="SBY":
    namajurusan="Surabaya"
    harga=300000
elif jurusan=="BL":
    namajurusan="Bali"
    harga=350000
else:
    namajurusan="Lampung"
    harga=500000
Jumlah=int(input("Masukkan Jumlah Beli: "))
if Jumlah>=3 :
    potongan=(Jumlah*harga) *0.1
else:
    potongan=0
total=(Jumlah*harga)-potongan
print("---------------------------------------------------")
print("                PENJUALAN TIKET BUS")
print("                        XYZ")
print("---------------------------------------------------")
print("Nama Pembeli     : "+str (pembeli))
print("Ho. Handphone    : "+str(no_hp))
print("Kode Jurusan yang dipilih: "+str(jurusan))
print("Nama Kota Tujuan "+str(namajurusan))
print("Harga        : ",+(harga))
print("Jumlah Beli  : ",+(Jumlah))
print("---------------------------------------------------")
print("potongan yang didapat    : ",+(potongan))
print ("Total Bayar  : ",+(total))
ubay=int(input("Masukkan yang Bayar : "))
uangkembali=ubay-total
print("Uang kembali : ",+uangkembali)
