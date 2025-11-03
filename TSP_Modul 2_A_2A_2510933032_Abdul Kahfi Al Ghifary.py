NAMA = input("Nama: ")
KELOMPOK = input("Kelompok: ")
ASBING = input("Asisten pembimbing: ") 
print(NAMA)
print(KELOMPOK)
print(ASBING)

NIM = input("Masukkan NIM: ")
PEMBAYARAN = NIM[6:9]
MEMBER = NIM[9:]


#Total belanja pelanggan
Total_belanja = int(PEMBAYARAN) * 1000
print("Total belanja =",Total_belanja)

#Jenis membership pelanggan, besar diskon, dan Total belanja setelah diskon
if (1 <= int(MEMBER) <= 4):
    MEMBER == "Member_silver"
    print("Member anda silver, besar diskonnya 5%")
    Total_setelah_diskon = Total_belanja * 0.95
    print(Total_setelah_diskon)
elif (5 <= int(MEMBER) <= 7):
    MEMBER == "Member_gold"
    print("Member anda gold, besar diskonnya 10%")
    Total_setelah_diskon = Total_belanja * 0.9
    print(Total_setelah_diskon)
elif (8 <= int(MEMBER) <= 9):
    MEMBER == "Member_platinum"
    print("Member anda platinum, besar diskonnya 15%")
    Total_setelah_diskon = Total_belanja * 0.85
    print(Total_setelah_diskon)
else:
    MEMBER == "Bukan_member"
    print("Anda bukan member")
    Total_setelah_diskon = Total_belanja

#Menentukan metode pembayaran dan Total tagihan
print("Tentukan metode pembayaran")
print("Metode pembayaran: T(Tunai), Q(QRIS), D(Debit)")
METODE = (input("Masukkan dalam angka metode pembayaran anda: "))
if METODE == "T":
    print("Total belanja anda =", Total_setelah_diskon)
elif METODE == "Q":
    print("Total belanja anda =", Total_setelah_diskon + 2500)
elif METODE == "D":
    print("Total belanja anda =", Total_setelah_diskon + 5000)
else:
    print("Metode pembayaran tidak ada")



    







    



