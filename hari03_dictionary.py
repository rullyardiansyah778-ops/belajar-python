# Dictionary => kanmus, key:value

kontak_telp = {
    #key:value
    "Aji": 889,
    "Farhan": 789,
    "Hery": 999
}
print(kontak_telp)

# indexing[]
print(kontak_telp["Hery"]) # indexing akses dictionary

# nambah data
kontak_telp["Aryo"] = 777
print(kontak_telp)

# ubah value
kontak_telp["Aryo"] = 888
print(kontak_telp)

# Hapus data
#pop()
kontak_telp.pop("Aryo")
print(kontak_telp)

#del
del kontak_telp["Aji"]
print(kontak_telp)

# keys()  => kunci
print(kontak_telp.keys())

# values()  => value
print(kontak_telp.values())

# items()  => keys and values
print(kontak_telp.items())

#nested dictionary => dictionary bersarang
karyawan = {
    "karyawan1":{
        "nama": "aryo",
        "ttl": 2002
    },
    "karyawan2":{
        "nama": "Farhan",
        "ttl": 2012
    },
    "karyawan3":{
        "nama": "Aji",
        "ttl": 2003
    }
}
print(karyawan['karyawan1']['nama']) # akses karywan1
print(karyawan)