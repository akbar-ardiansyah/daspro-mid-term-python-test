print("Akbar Ardiansyah - 260601010120") 

# jumlah = int(input("Banyak mahasiswa: "))
# total = 0
# for i in range(1, jumlah):
# nilai = input("Nilai ke-" + i + ": ")
# total = total + nilai
# rata = total / jumlah
# print("Rata-rata:", rata)
# if rata >= 80:
# print("Predikat A")
# elif rata >= 70
# print("Predikat B")
# elif rata >= 85:
# print("Predikat Istimewa")
# else:
# print("Predikat C")


jumlah = int(input("Banyak mahasiswa: "))
total = 0
for i in range(1, jumlah + 1):
    nilai = float(input("Nilai ke-" + str(i) + ": "))
    total = total + nilai
rata = total / jumlah
print("Rata-rata:", rata)
if rata >= 85:
    print("Predikat Istimewa")
elif rata >= 80:
    print("Predikat A")
elif rata >= 70:
    print("Predikat B")
else:
    print("Predikat C")



