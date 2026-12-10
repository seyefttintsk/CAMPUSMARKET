urunler{
  {"kahve",45,20},
  {"sandvic",75,15},
  {"su",10,50},
  {"cikolata",30,4},
}

for urun in urunler
print("urun[0],urun[1],urun[2],"adet")

if urun[2]<5:
    print("Kritik stok")

def satis_yap():
  ad=input("Ürün adı")
  adet=int(input("satis miktarı:"))
     for urun in urunler:
       if urun [0]==ad:
         if 0 adet <=urun[2]:
         urun[2]-=adet
         return adet *urun[1]
       else:
         print("Gecersiz miktar veya yetersiz stok!)
               return0
     print("Urun bulunmadı")
     return0
toplam_gelir=0
for i in range(3):
  toplam_gelir+=satis_yap()
print("Toplam gelir:",toplam_gelir,"TL")                                                                                                                                                   

def rapor_olustur():
  with open("rapor.txt","w",encoding="utf-8")as dosya:
      dosya.write("MARKET SATIS RAPORU n")

      for urun in urunler:
        dosya.write(f"Toplam gelir:{toplam_gelir}TL")

       dosya.write   
