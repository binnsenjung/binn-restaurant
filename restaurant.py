# ==============================
# GABRIEL RESTAURANT v1.0
# Restaurant Management System
# ==============================

print("=" * 35)
print("       GABRIEL RESTAURANT")
print("=" * 35)

# Daftar menu
menu = {
    1: ("Roti jalah maklimbah biadap", 15000),
    2: ("Air tawar suci penghancur lambung", 12000),
    3: ("Nasgor lumpur panas ", 18000),
    4: ("Nasik keras", 20000),
    5: ("Es krim spesial ABCD uncle muthu", 0),
    6: ("Ikan hiu bakar ", 88000),
    7: ("Air Mineral", 1000000)
}

# Menampilkan menu
print("\nDAFTAR MENU")

for nomor, item in menu.items():
    print(f"{nomor}. {item[0]} - Rp{item[1]:,}")

# Menyimpan pesanan
pesanan = []
total = 0

# Memesan makanan
while True:
    try:
        pilihan = int(input("\nPilih nomor menu (0 untuk selesai): "))

        if pilihan == 0:
            break

        if pilihan not in menu:
            print("Menu tidak tersedia!")
            continue

        jumlah = int(input("Jumlah pesanan: "))

        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            continue

        nama, harga = menu[pilihan]

        subtotal = harga * jumlah
        total += subtotal

        pesanan.append((nama, jumlah, subtotal))

        print(f"{nama} berhasil ditambahkan!")

    except ValueError:
        print("Masukkan angka yang benar!")

# Cetak struk
print("\n" + "=" * 35)
print("          STRUK PEMBAYARAN")
print("=" * 35)

for nama, jumlah, subtotal in pesanan:
    print(f"{nama} x{jumlah} = Rp{subtotal:,}")

print("-" * 35)
print(f"TOTAL PEMBAYARAN: Rp{total:,}")
print("=" * 35)
print("     TERIMA KASIH!")
print("       SILAKAN DATANG KEMBALI")
print("=" * 35)


