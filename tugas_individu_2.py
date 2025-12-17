# Program Searching dan Sorting

def urut_bubble(daftar):
    for putar in range(len(daftar)):
        for cek in range(0, len(daftar) - putar - 1):
            if daftar[cek] > daftar[cek + 1]:
                daftar[cek], daftar[cek + 1] = daftar[cek + 1], daftar[cek]

def cari_linear(daftar, target):
    indeks = 0
    while indeks < len(daftar):
        if daftar[indeks] == target:
            return indeks
        indeks += 1
    return None


nilai = []
total = int(input("Masukkan jumlah data nilai: "))

for i in range(total):
    angka = int(input(f"Masukkan nilai ke-{i+1}: "))
    nilai.append(angka)

print("\nData sebelum diurutkan:")
print(nilai)

urut_bubble(nilai)

print("\nData setelah diurutkan:")
print(nilai)

dicari = int(input("\nMasukkan nilai yang ingin dicari: "))

hasil = cari_linear(nilai, dicari)

if hasil is not None:
    print(f"Nilai {dicari} ditemukan pada indeks {hasil}")
else:
    print(f"Nilai {dicari} tidak ditemukan")
