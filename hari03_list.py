#List [] => data terstruktur dimulai dari index 0

list_siswa = []

#method untuk menambah data ke dalam list
#append()
list_siswa.append("Farhan")
print(list_siswa)
list_siswa.append("Aji")
list_siswa.append("Herry")
print(list_siswa)

#menambahkan di urutan tertentu insert()
list_siswa.insert(0,"aryo")
list_siswa.insert(2,"darto")
print(list_siswa)

list_siswa.append("Farhan") #duplikat elemen....dijinkan
print(list_siswa)

#menghapus elemen list
# remove()
list_siswa.remove("Farhan")
print(list_siswa)

# pop() menghapus elemen berdasarkan index
list_siswa.pop(0)
print(list_siswa)

#cara akses elkemen di list
# indexing => index dari 0

print("data pertama: ",list_siswa[0]) # ini ambil posisi awal

#list slicing (memotong list)
print(list_siswa[0:2]) # menampilkan data index 0 dan 1

