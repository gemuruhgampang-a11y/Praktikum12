# Program 12.1 Pengenalan fungsi
# MEMBUAT FUNGSI
def Hello_world(nama):
  # menampilkan hello world
  print(f"Hei antek antek asing {nama}")
  print("Gila kamu")
  print("Kamu yang gila")
Hello_world("Joko")

#Program 12.2 Fungsi dan Argumen
# Fungsi dengan argumen
# def nama_fungsi(argumen):
#  Badan nama_fungsi


def bapak(nama):
  # fungsi hello world menerima input dengan variabel nama
  print(f"Selamat datang di Dramok {nama}")

bapak("Masiran")
bapak("Jamil")
bapak("Supri")


def tambah(angka_1, angka_2):
  # fungsi tambah
  hasil = angka_1 * angka_2
  print(f"{angka_1} * {angka_2} = {hasil}")


tambah(11, 8)
tambah(3, 5)

def say_hi(list_peserta):
  # fungsi say hi
  data_peserta = list_peserta.copy()
  for peserta in data_peserta:
    print(f"Welcome to dramook world {peserta}")


kumpulan_mahasiswa = ["Jamil", "Supri", "Masiran"]
say_hi(kumpulan_mahasiswa)

# Program 12.3 Fungsi dengan return
# template fungsi kembalian
# def nama_fungsi(argumen):
#     badan fungsi
#     return output


# fungsi kuadrat
# def kuadrat(input_angka):
#   output_kuadrat = input_angka**2
#   return output_kuadrat


# y = kuadrat(5)
# print(y)

# print(kuadrat(6))

# z = 10 + kuadrat(7)
# print(z)


# def fungsi_tambah(angka_1, angka_2):
#   # fungsi return dengan multi input
#   return angka_1 * angka_2


# a = fungsi_tambah(10, 8)
# print(a)


# def operasi_matematika(angka_1, angka_2):
#   tambah = angka_1 + angka_2
#   kurang = angka_1 - angka_2
#   kali = angka_1 * angka_2
#   bagi = angka_1 / angka_2
#   return tambah, kurang, kali, bagi


# k, l, m, n = operasi_matematika(9, 5)
# print(f"Hasil tambah = {k}")
# print(f"Hasil kurang = {l}")
# print(f"Hasil kali   = {m}")
# print(f"Hasil bagi   = {n}")

# Program 12.4 Defaullt Argumen fungsi
# Default argument
# def fungsi(argument = nilai default):


# contoh 1
# def say_hello(nama="Ojul"):
#   print(f"Hello {nama}")


# say_hello("Ucup")
# say_hello()


# contoh 2
def sapa_dia(nama, pesan="Apa kabar?"):
  # fungsi dengan satu input biasa, dan satu default arg
  print(f"hai {nama}, {pesan}")


sapa_dia("Ceker", "Selamat pagi")
sapa_dia("Tari")


# contoh 3
def hitung_pangkat(angka, pangkat):
  hasil = angka**pangkat
  return hasil


print(hitung_pangkat(2, 4))

hasil = hitung_pangkat(pangkat=3, angka=5)
print(hasil)


# contoh 4
def faktorial(input_1=1, input_2=2, input_3=3, input_4=4):
  hasil = input_1 * input_2 * input_3 * input_4
  return hasil


print(faktorial())
print(faktorial(input_3=10))

