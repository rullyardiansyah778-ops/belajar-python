#Looping
# for loop
for i in range(1, 11): # start, stop, step
    print("data ke ",i)

# while loop
i = 1
while i <= 10:
    print("data ke ",i)
#increment
    i += 1 # i = i + 1

#
list_nilai = [10, 20, 40, 60, 80]
for nilai in list_nilai:
    print("nilai anda : ",nilai)

# cetak bil genap 1 sd 20
for i in range(2,21,2):
    print("Bil genap ", i)

#timer 5 detik
timer = 7

while timer > 0:
    print(timer)
    timer -= i
print("lari")

#Tabel perkalian 5
for i in range(1,11):
    print(f"5 x {i} = {i*5}")