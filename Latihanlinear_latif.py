# fungsi
nama = input("masukkan nama:")
def linear_search(daftar_data, target):
    panjang_data = len(daftar_data)

    for index in range(panjang_data):
        if daftar_data[index] == target:
            return index
    return -1

antrian = ["juan", "fatur", "ilham", "fauzan", "andi"]
posisi = linear_search(antrian, nama)
if posisi != -1:
    print("Posisi index ke -", posisi)
else:
    print ("Data Tidak Ada")