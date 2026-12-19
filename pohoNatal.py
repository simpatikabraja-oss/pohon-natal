import random 
tinggiPohon = 3
tinggiDaun = 9

#warna 
merah = "\033[1;31m"
kuning = "\033[1;33m"
hijau = "\033[1;32m"
biru = "\033[1;34m"
magenta = "\033[1;35m"
cyan = "\033[1;36m"
coklat = "\033[38;5;130m"
tutup = "\033[0m"


polaRandom = ("^", "^", "^", "o")
warnaHiasan = (merah, kuning, biru, magenta, cyan)


for i in range(tinggiDaun):
    spasi = " " * (tinggiDaun - i)
    
    if i == 0:
        print(f"{spasi}{kuning}*{tutup}")
    else:
        barisDaun = []
        for k in range (2 * i + 1):
            polaSekarang = random.choice(polaRandom)
            if polaSekarang == "o":
                warnaSekarang = random.choice(warnaHiasan)
            else:
                warnaSekarang = hijau
            barisDaun.append(f"{warnaSekarang}{polaSekarang}{tutup}")
        print(spasi + "".join(barisDaun))
        
for i in range(tinggiPohon):
    spasi = " " * (tinggiDaun - 1)
    batang = f"{coklat}{'|' * 2}{tutup}"
    print(spasi + batang + spasi )
    