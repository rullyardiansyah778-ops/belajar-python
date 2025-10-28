# function => block kode terorganisir

#contoh function
def tambah(angka1, angka2):
    return angka1 + angka2

tambah(13, 2)

#syntax / cara menulis
'''
def nama_function(param1, param2):
    #blok kode function

#panggil function
nama_function(isi_paramter)
'''

#1. function tanpa parameter
def sapa():
    print("halo coba function")

#panggil function sapa
sapa()

#2. function dengan parameter
def sapa(nama):
    print(f"halo nama saya {nama}")

#panggil
sapa("farhan")

#3. function dgn return value / nilai kembali
def kali(a, b):
    return a * b
a=5
b=6
hasil = kali(a, b)
print(hasil)

angka3 = int(input("masukkan nilai 1 "))
angka4 = int(input("masukkan nilai 2 "))

print(kali(angka3, angka4))

#4. Function dengan default parameter
def sapa(nama, lokasi = "Indonesia"):
    print(f"halo saya {nama}, sekarang ada di {lokasi}")

sapa("heri")
sapa("ujang","mekkah")