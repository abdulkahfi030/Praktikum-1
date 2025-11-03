NIM = (input("Masukkan NIM anda: "))
print("PIN adalah 4 digit belakang NIM")
PIN = NIM[6:10]
percobaan = 0
percobaan_maksimal = 3
while percobaan<percobaan_maksimal:
    MasukkanPIN = (input("Masukkan PIN: "))
    if MasukkanPIN == PIN:
        print(("PIN anda benar, Selamat menonton"))
        while True:
            print("Berikut daftar film yang tersedia:")
            print("(1)Toy story")
            print("(2)Sonic the Hedgehog")
            print("(3)Super Mario Movie")
            print("(4)Jumanji")

            pilihan = input("Masukkan pilihan anda dalam angka: ")

            
            if pilihan == "1":
                harga = 50000
                print("film pilihan anda adalah Toy story")
            elif pilihan == "2":
                harga = 55000
                print("film pilihan anda adalah Sonic the Hedgehog")
            elif pilihan == "3":
                harga = 60000
                print("film pilihan anda adalah Super Mario Movie")
            elif pilihan == "4":
                harga = 65000
                print("film pilihan anda adalah Jumanji")
            else:
                print("pilihan film tidak tersedia")
                continue
            jumlah_tiket = int(input("Masukkan jumlah tiket yang dipesan: "))
            harga_tiket = jumlah_tiket * harga
            print("harga tiket anda adalah",harga_tiket)

            print("Apakah anda ingin melakukan transaksi lagi: (ya)/(tidak)")
            transaksi_lagi = input("Masukkan pilihan anda: ")
            if transaksi_lagi == "ya":
                continue
            elif transaksi_lagi == "tidak":
                break
        break    

    else:
        percobaan += 1         
        print("PIN salah! Percobaan ke-", percobaan)  
        
        

print("Terimakasih sudah menggunakan layanan kami")


   