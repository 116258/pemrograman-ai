
# Program 5: Penjumlahan Setiap Digit Angka

angka = 1234

angka_string = str(angka)

jumlah = 0

for digit in angka_string:
    jumlah = jumlah + int(digit)

print("Angka =", angka)
print("Jumlah dari angka =", jumlah)
