print("=====TINGKAT KEPUASAN PELANGGAN=====")
print("HAIII TERIMA KASIH TELAH BERBELANJA DI TOKO KAMI, BISAKAH KAMU BERI RATING KEPUASAN TERHADAP PELAYANAN KAMI")
teks = input("bisa/tidak => ")

if teks=="bisa":
    keterangan = "baikkk,terima kasih telah menyempatkan waktunya"
    print(keterangan)
    print("berikan persentase dalam bilangan pecahan contoh kalo 85% maka 0.85")
    persentase = float(input("BERIKAN RATINGMU = "))
    if persentase >=0.85 and persentase <=0.100:
        print("WAHHH KAMU SANGAT PUAS DENGAN PELAYANAN KAMI YAAA")
        print("TERIMA KASIH RATING YANG KAMU BERIKAN AKAN KAMI PERTAHANKAN")
    elif persentase >=0.75 and persentase <= 0.84:
        print("YESSS KAMU CUKUP PUAS DENGAN PELAYANAN KAMI")
        print("TERIMA KASIH RATINGMU,AKAN KAMI TINGKATKAN DAN PERTAHANKAN")
    elif persentase >=0.55 and persentase <= 0.74:
        print("BAIK BAIK NAMPAK BIASA SAJA PELAYANAN KAMI")
        print("TERIMA KASIH RATINGMU, AKAN KAMI TINGKATKAN SECEPATNYA")
    elif persentase >=0.00 and persentase <=0.54:
        print("WAHHH AKU MINTA MAAF YAAA ATAS KEKECEWAANMU TERHADAP PELAYANAN KAMI")
        print("TERIMA KASIH RATINGMU, KAMI AKAN SEGERA BERBENAH DAN MENGEVALUASI KEKURANGAN KAMI, KAMU BISA ISI KRITIKAN KAMU YAAAA")
        kritik = input("MASUKKAN/KRITIK => ")
        print(kritik)
    else :
        print("=====ERRORR=====")
else :
    keterangann = "okeiii mungkin lain kali bisaaa yaaa, terima kasih"
    print(keterangann)


print("BAIKKK TERIMA KASIH SUDAH MEMBERIKAN KRITIK PADA KAMI, KAMI AKAN SEGERA MEMPERBAIKI")