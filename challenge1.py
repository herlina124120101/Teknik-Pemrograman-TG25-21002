def hitung_total(harga, jumlah, diskon=0):
    total = harga * jumlah

    if diskon > 0:
        total = total - (total * diskon / 100)

    return total


# Contoh penggunaan
harga = int(input("Masukkan harga barang: "))
jumlah = int(input("Masukkan jumlah barang: "))
diskon = int(input("Masukkan diskon (%): "))

hasil = hitung_total(harga, jumlah, diskon)
print("Total harga setelah diskon:", hasil)
