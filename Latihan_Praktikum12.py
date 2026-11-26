import math

# a. Fungsi menghitung luas persegi panjang
def hitung_luas_persegi_panjang(panjang, lebar):
    return panjang * lebar
p = float(input("Masukkan panjang: "))
l = float(input("Masukkan lebar: "))
hasil = hitung_luas_persegi_panjang(p, l)
print(f"Luas Persegi Panjang = {hasil}")

# b. Hitung volume balok
def hitung_volume_balok(panjang, lebar, tinggi):
    return panjang * lebar * tinggi

p = float(input("Masukkan panjang: "))
l = float(input("Masukkan lebar: "))
t = float(input("Masukkan tinggi: "))
hasil = hitung_volume_balok(p, l, t)
print(f"Volume Balok = {hasil:.2f}")
                    
# c. menghitung luas lingkaran
def hitung_luas_lingkaran(jari_jari):
    return math.pi * (jari_jari ** 2)

r = float(input("Masukkan jari-jari: "))
hasil = hitung_luas_lingkaran(r)
print(f"Luas Lingkaran = {hasil:.2f}")

# d. Fungsi menghitung volume bola
import math
def hitung_volume_bola(jari_jari):
    return (4 / 3) * math.pi * (jari_jari ** 3)

r = float(input("Masukkan jari-jari: "))
hasil = hitung_volume_bola(r)
print(f"Volume Bola = {hasil:.2f}")