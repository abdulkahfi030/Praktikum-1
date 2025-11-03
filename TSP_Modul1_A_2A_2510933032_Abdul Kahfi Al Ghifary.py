NAMA = input("Masukkan Nama: ")
KELOMPOK = input("Masukkan Kelompok: ")
ASISTEN_PEMBIMBING = input("Masukkan Asisten Pembimbing: ")
print(NAMA)
print(KELOMPOK)
print(ASISTEN_PEMBIMBING)

biaya_energi = 1500
biaya_beban_tetap_bulan = 20000
pajak_penggunaan_listrik_bulan = 0.05 

NIM = input("Masukkan NIM: ")
AB = NIM[6:8]
CD = NIM[8:]

#Tentukan nilai AB dan CD
print("Nilai AB:", (AB))

print("Nilai CD:", (CD))

#Tentukan total pemakaian kWh dalam 2 bulan
Total_kWh = (int(AB) + int(CD))
print("Total kWh:", (Total_kWh))

#Biaya energi pada masing masing bulan
biaya_bulan_pertama = int(AB) * biaya_energi
biaya_bulan_kedua = int(CD) * biaya_energi
print("biaya bulan pertama:", (biaya_bulan_pertama))
print("biaya bulan kedua:", (biaya_bulan_kedua))

#Hitung biaya selama dua bulan sebelum pajak dan biaya admin
biaya_dua_bulan = (biaya_bulan_kedua + biaya_bulan_pertama)
print("biaya 2 bulan:",(biaya_dua_bulan))

#Hitung pajak pada total dua bulan
pajak_total_dua_bulan = (0.05 * biaya_energi * int(AB)) + (0.05 * biaya_energi * int(CD))
print("pajak total 2 bulan:",(pajak_total_dua_bulan))

#Hitung biaya admin / 2 bulan
biaya_admin_dua_bulan = 0.02 * (biaya_dua_bulan + pajak_total_dua_bulan + (biaya_beban_tetap_bulan * 2))
print("biaya admin per dua bulan:", (biaya_admin_dua_bulan))

#Hitung total tagihan biaya pada 2 bulan
total_tagihan_selama_dua_bulan = biaya_dua_bulan + (biaya_beban_tetap_bulan * 2) + pajak_total_dua_bulan + biaya_admin_dua_bulan
print("total tagihan selama 2 bulan:", (total_tagihan_selama_dua_bulan))




            
