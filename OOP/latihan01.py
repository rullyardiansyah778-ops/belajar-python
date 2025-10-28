#membuat class buku
class Buku:
    #attribut
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
        self.status_pinjam = False

    def info_buku(self):
        status = "Dipinjam" if self.status_pinjam else "Tersedia"
        print(f"Judul Buku : {self.judul}")
        print(f"Penulis : {self.penulis}")
        print(f"Tahun : {self.tahun}")
        print(f"Status Buku : {status}")
        print("=" * 30)

    def pinjam(self):
        if not self.status_pinjam:
            self.status_pinjam = True
            print(f"Buku {self.judul} berhasil dipinjam")
        else:
            print(f"Buku {self.judul} sudah dipinjam")

    def kembalikan(self):
        if self.status_pinjam:
            self.status_pinjam = False
            print(f"Buku {self.judul} telah dikembalikan")
        else:
            print(f"Buku {self.judul} belum dipinjam, jadi tidak perlu dikembalikan")

class Perpustakaan:
    def __init__(self):
        self.daftar_buku = []

    def tambah_buku(self, buku):
        self.daftar_buku.append(buku)
        print(f"Buku '{buku.judul}' berhasil ditambahkan ke perpustakaan")

    def tampilkan_semua_buku(self):
        if not self.daftar_buku:
            print("Belum ada buku di perpustakaan")
        else:
            print("\nDaftar Buku di Perpustakaan")
            print("-" * 30)
            for buku in self.daftar_buku:
                buku.info_buku()

    def cari_buku(self, judul):
        ketemu = False
        for buku in self.daftar_buku:
            if buku.judul.lower() == judul.lower():
                print("\nBuku ditemukan")
                buku.info_buku()
                ketemu = True
                break
        if not ketemu:
            print(f"Buku dengan judul {judul} tidak ditemukan")

#membuat objek buku
buku1 = Buku("Laskar Pelangi", "Andrea Hirata", 2005)
buku2 = Buku("Negeri 5 Menara", "AHmad Fuadi", 2009)
buku3 = Buku("Bumi", "Tere Liye", 2005)

#membuat objek perpustakaan
perpus = Perpustakaan()

#tambah buku
perpus.tambah_buku(buku1)
perpus.tambah_buku(buku2)
perpus.tambah_buku(buku3)

#tampilkan semua buku
perpus.tampilkan_semua_buku

#mencari buku
print("\nMencari buku 'Laskar Pelangi':")
perpus.cari_buku("Laskar Pelangi")

#pinjam dan tampilkan status
print("\nMeminjam buku 'Laskar Pelangi'")
buku1.pinjam()
buku1.info_buku()

#kembalikan buku
print("\nMengembalikan buku 'Laskar Pelangi'")
buku1.kembalikan()
buku1.info_buku()