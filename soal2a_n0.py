print("Akbar Ardiansyah - 260601010120")
# n = 6
# langkah = 0
# while n != 1:
#     if n % 2 == 0:
#         n = n // 2
#     else:
#         n = 3 * n + 1
#     langkah = langkah + 1
# print("Jumlah langkah:", langkah)

# Kode 2: trace table otomatis

# n = 6
# langkah = 0
# iterasi = 0
# print("Iterasi | n sebelum | n % 2 == 0 | n sesudah | langkah")
# while n != 1:
#     iterasi = iterasi + 1
#     sebelum = n
#     kondisi = (n % 2 == 0)
#     if kondisi:
#         n = n // 2
#     else:
#         n = 3 * n + 1
#     langkah = langkah + 1
#     print(iterasi, "|", sebelum, "|", kondisi, "|", n, "|", langkah)
# print("Jumlah langkah:", langkah)

# Kode 3: kasus n = 0
n = 0
langkah = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    langkah = langkah + 1
    if langkah == 10:  # batas pengaman, hanya untuk pengujian
        print("Berhenti paksa, n masih =", n, "setelah", langkah, "langkah")
        break