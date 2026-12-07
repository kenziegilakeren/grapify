def tambah(a, b):
    return a + b

def kali(a, b):
    return a * b

def hitung(a, b):
    jumlah = tambah(a, b)
    hasil = kali(jumlah, 2)
    return hasil

if __name__ == "__main__":
    print(hitung(3, 4))
