nama = (input("Nama Karyawan : "))
gol = int (input("Masukan Golongan Jabatan [1/2/3]: "))
pend = (input("Masukan Pendidikan [SMA/D1/D3/S1]: "))
Jam_kerja = int (input("Masukan jumlah jam kerja : "))

gaji_pokok = 300000

if gol ==1:
    Tunjangan_golongan=0.05*300000
elif gol==2:
    Tunjangan_golongan=0.1*300000
elif gol==3:
    Tunjangan_golongan=0.15*300000
else:
   print("Maaf yang anda masukan tidak valid")

if pend.upper()=='SMA':
    Tunjangan_pendidikan=0.025*300000
elif pend.upper()=='D1':
    Tunjangan_pendidikan=0.05*300000
elif pend.upper()=='D3':
    Tunjangan_pendidikan=0.2*300000
elif pend.upper()=='S1':
    Tunjangan_pendidikan=0.3*300000
else:
    print("Maaf data yang anda masukan tidak valid")

if Jam_kerja>=8:
    jam=Jam_kerja-8
    lembur=jam*3500
else:
    print("Anda tidak mendapatkan uang lembur")

total_gaji=(gaji_pokok+lembur+Tunjangan_golongan+Tunjangan_pendidikan)

print("                 Program Hitung Gaji Karyawan")
print("===============================================")
print("Nama Karyawan : "+str(nama))
print("Kategori Golongan : "+str(gol))
print("Pendidikan Terakhir : "+str(pend))
print("Jumlah Jam Kerja : "+str(Jam_kerja))
print("===============================================")
print("Untuk karyawan yang bernama : "+str(nama))
print("Jumlah honor yang diterima")
print("Tunjangan Jabatan :Rp.",int(Tunjangan_golongan))
print("Tunjangan Pendidikan :RP.",int(Tunjangan_pendidikan))
print("Honor Lembur :Rp.",int(lembur))
print("Total Gaji:RP.",int(total_gaji))
