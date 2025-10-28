# variable
# nama harus seusuai konteks
# misal 
usia = 25 # variabel adalah 'usia'
# Case sensitive
Usia = 30 # variabel adalah 'Usia' 
# usia >< Usia
#rekomendasi penamaan variabel
# camel case 
UsiaSiswa = 24
# snake case
usiaSiswa = 35
#pascal case
usia_siswa = 44

# Python Type Data

# type data string/text
nama = "Hery"
print(type(nama))

# type data integer
print(type(usiaSiswa))

# type data float
tinggi_badan = 169.5
print(type(tinggi_badan))

#type data boolean
suka_python = True
print(type(suka_python))

#type data Sequence = urutan
#type data List = daftar - []
nama_siswa = []
nama_siswa = ["Aji","Farhan","Hery",22,5.6,True]
print(type(nama_siswa))
print(nama_siswa)
print(nama_siswa[2])
#type data tuple = () nilai nya tetap dan tidak bisa diubah
nama_hari = ("Senin","Selasa","Rabu")
print(type(nama_hari))
print(nama_hari[0])
#type data range = rentang
angka=range(1,10,2) # start, stop, step
angka1=range(10) # start = 0 stop 10 step = 1
print(type(angka))
print(angka)
print(angka1)

# type data Set = himpunan {}
hobi_siswa={"mancing","baca","nulis","renang"}
print(type(hobi_siswa))
print(hobi_siswa)

#type data Dictionary -> key:value
kontak_telp = {"aji":787,"farhan":976,"hery":444}
print(type(kontak_telp))


#STRING
Namanya = "Hery"
print("nama saya adalah : ",Namanya)
teks="Aji suka programming python katanya"
#akses huruf tertentu menggunakan index
print(teks[0]) #index awal

#string slicing
print(teks[0:8]) # start:stop(batas atas)
print(teks[4:]) # start sampai selesai

#STring format
nama="Farhan"
hobi="Mancing"
print("hallo nama saya ",nama)
print("hobi saya ",hobi)
#format (f""") -> gunakan huruf f sebelum tanda kutip "" {variable}
print(f"nama saya {nama} hobi saya {hobi}")

#input
#ini tutup dulu mulai
#nama = input("masukkan nama anda : ")
#usia = int(input("masukkan usia anda :"))
#hobi = input("tuliskan hobi anda :")
#\n = > new line
#print(f"Data diri\nNama : {nama}\nUsia : {usia}\nHobi : {hobi}")
#ini nanti dibuka sselesai

#control flow aritmetik
a = 10
b = 3
print(a+b) # operator +
print(a-b) # operator -
print(a*b) # operator *
print(a/b) # operator /
print(a**b) # operator pangkat (**)
print(a%b) # operator sisa hasil bagi / modulus (%)

phi=3.14
r=7
luas_lingkaran = phi*(r**2)
print("Luas lingkaran : ",luas_lingkaran)

#Operator Comparison
print(a<b) #lebih kecil
print(a>b) #lebih besar
print(a<=b) #lebih kecil sama dengan
print(a>=b) # lebih besar sama dengan
print(a==b) # sama dengan
print(a!=b) # tidak sama dengan

#Operator logika (and or not)
print("ini operator logika=================================")
print(a>b and a>=b) # true dan true
print(a>b and a<b) #true dan false
print(a>b or a<b) #true atau false
print(not(a>b and a>=b)) #ini akan false

#Control flow IF
"""
if(kondisi => true):
    blok kode yang akan dieksekusi
"""
nilai_siswa = 90
if nilai_siswa >= 90:
    print("grade A")
#Control flow IF ELSE
nilai_siswa = 89
if nilai_siswa >= 90:
    print("grade A")
else:
    print("kurang gacor")
#Control flow IF ELIF ELSE
nilai_siswa = int(input("masukan nilai : "))
if nilai_siswa >= 90:
    print("grade A")
elif nilai_siswa < 90 and nilai_siswa >= 80:
    print("grade B")
elif nilai_siswa < 80 and nilai_siswa >= 70:
    print("grade C")
else:
    print("kurang gacor")

# lower upper
teks = "saya belajar coding"
print(teks.lower())
print(teks.upper())
print(teks.capitalize())

# increment