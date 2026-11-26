# 1. Fungsi luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    hasil = panjang * lebar
    return hasil

# 2. Fungsi volume persegi panjang atau balok
def volume_persegi_panjang(panjang, lebar, tinggi):
    hasil = panjang * lebar * tinggi
    return hasil

# 3. Fungsi luas lingkaran
def luas_lingkaran(jari_jari):
    hasil = (22/7) * jari_jari ** 2
    return hasil

# 4. Fungsi volume bola
def volume_bola(jari_jari):
    hasil = (4/3) * (22/7) * jari_jari ** 3
    return hasil

#program utama
print("====== MENGHITUNG LUAS DAN VOLUME ======")

print("\n1. Luas Persegi Panjang")
p = float(input("masukkan panjang: "))
l = float(input("masukkan lebar: "))
print("Luas persegi panjang =", luas_persegi_panjang(p, l))

print("\2. Volume Persegi Pnajang atau Balok")
p = float(input("masukkan panjang: "))
l = float(input("masukkan lebar: "))
t = float(input("masukkan tinggi: "))
print("Volume persegi panjang =", volume_persegi_panjang(p, l, t))

print("\3. Luas Lingkaran")
r = float(input("masukkan jari-jari: "))
print("Luas lingkaran =", luas_lingkaran(r))

print("\4. Volume Bola")
r = float(input("masukkan jari-jari: "))
print("Volume bola=", volume_bola(r))

