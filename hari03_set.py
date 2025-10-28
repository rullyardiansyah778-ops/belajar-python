#set {} => himpunan

set_siswa={} # kosong

set_siswa={"Farhan", "Aji", "Herry"}
print(set_siswa)

#menthod menambah data ke dalam set
#add()

set_siswa.add("Bujang")
print(set_siswa)

# method untuk menghapus data dalam set
# remove()
set_siswa.remove("Aji") # case sensitive
print(set_siswa)

# method untuk menghapus data dalam set tanpa error
# discard()
set_siswa.discard("ji") 
print(set_siswa)

# Irissan (intersection), gabungan(join), selisih
set_siswa_a = {"aji","farhan","heri"}
set_siswa_b = {"aji","farhan","aryo"}

# irisan (&)
print("Irisan ",set_siswa_a & set_siswa_b)

# gabungan (|)
print("gabungan ",set_siswa_a | set_siswa_b)

# selisih (-)
print("selisih ",set_siswa_a - set_siswa_b)
print("selesih ",set_siswa_b - set_siswa_a)