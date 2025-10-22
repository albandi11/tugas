print("===================================")
kode_baju = input("masukan kode baju [sp/ad] : ")
ukuran = input("masukan ukuran baju [s/m] : ")
if kode_baju == "sp" or kode_baju == "sp" :
    merk = "superdry"
    if ukuran=="S" or ukuran=="s" :
        harga = 450000
    elif ukuran=="M" or ukuran=="m" :
        harga = 500000
    else:
        harga = 0
elif kode_baju == "AD" or kode_baju == "ad" :
    merk = "adidas"
    if ukuran=="s" or ukuran=="S" :
        harga = 650000
    elif ukuran=="M" or ukuran=="m" :
        harga = 700000
    else:
        harga = 0
else:
    merk = "anda salah input kode merk"
    harga = 0
print("=================================================")
print("merk baju    : "+str(merk))
print("harga baju   : Rp.", harga)