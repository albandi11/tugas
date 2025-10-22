gp = int(input("Gaji pokok: "))
jk = int(input("Total jam kerja: "))

tjg = 0.2 * gp

if jk > 200:
    lm = (jk - 200) * 20000
else:
    lm = 0

total = gp + tjg + lm
pajak = 0.1 * total
gaji_bersih = total - pajak

print("Gaji bersih = Rp", int(gaji_bersih))
print("total = Rp", int(total))
print("pajak = RP", int(pajak))