# Program sederhana mengecek kesegaran buah

print("=== Cek Kesegaran Buah ===")

warna = input("Masukkan warna buah (cerah/pucat): ")
bau = input("Masukkan bau buah (segar/busuk): ")
tekstur = input("Masukkan tekstur buah (keras/lembek): ")

if warna == "cerah" and bau == "segar" and tekstur == "keras":
    print("Buah masih segar dan layak dimakan.")
else:
    print("Buah kemungkinan tidak segar.")