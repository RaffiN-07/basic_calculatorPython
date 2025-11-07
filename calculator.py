def kalkulator():  # Title
    menu = """
======== Kalkulator Sederhana =======
Pilih Operasi:
1. Penjumlahan
2. Pengurangan
3. Perkalian
4. Pembagian
=============================
"""

    for line in menu.strip().split("\n"):
        print(line.center(40))

kalkulator()


pilihan = input("\nMasukkan pilihan operasi (1/2/3/4): ") # Input user

if pilihan in ['1', '2', '3', '4']:
  try:
    a = float(input("Masukkan angka pertama: "))
    b = float(input("Masukkan angka kedua: "))

    if pilihan == '1':
        hasil = a + b
        print(f"Hasil penjumlahan {a} + {b} = {hasil}")

    elif pilihan == '2':
        hasil = a - b
        print(f"Hasil pengurangan {a} - {b} = {hasil}")

    elif pilihan == '3':
        hasil = a * b
        print(f"Hasil perkalian {a} x {b} = {hasil}")

    elif pilihan == '4':
        if a == 0 or b == 0:  
            print("Pembagian dengan nol tidak diperbolehkan")
        else:
            hasil = a / b
            print(f"Hasil pembagian {a} : {b} = {hasil}")
  
  except ValueError: # Error handling user saat memasukkan angka untuk dihitung
    print("Input harus berupa angka!")

else:
    print("Input tidak Valid!") # Error handling saat user memasukkan pilihan operasi
 