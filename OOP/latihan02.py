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

    def tambah_buku(self): #menggunakan metode input by user
        print("\n=== Tambah Buku Baru ===")
        judul = input("Masukkan Judul Buku :")
        penulis = input("Masukkan Nama Penulis :")
        tahun = int(input("Masukkan Tahun :"))

        buku_baru = Buku(judul, penulis, tahun)
        self.daftar_buku.append(buku_baru)
        print(f"Buku '{judul}' berhasil ditambahkan ke perpustakaan")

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

#Program Utama

#membuat objek perpustakaan
perpus = Perpustakaan()

while True:
    print("\n=== MENU PERPUSTAKAAN ===")
    print("1. Tambah Buku Baru")
    print("2. Lihat Daftar Buku")
    print("3. Cari Buku")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4):")

    if pilihan == "1":
        perpus.tambah_buku()
    elif pilihan == "2":
        perpus.tampilkan_semua_buku()
    elif pilihan == "3":
        judul = input("Masukkan Judul Buku yang dicari :")
        perpus.cari_buku(judul)
    elif pilihan == "4":
        print("Terima Kasih ! Program selesai")
        break
    else:
        print("Tidak ada menu yang dipilih")

