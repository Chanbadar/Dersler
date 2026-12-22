# NDP 8. Hafta · Adım 2: Alan, iki nesne ve referans
# Çalıştırma: py -3 adimlar/python/adim2.py


class Araba:
    def bilgi_yaz(self):
        print(f"Marka: {self.marka}")


a1 = Araba()
a1.marka = "Toyota"            # alan, ilk atamada oluşur
a2 = Araba()
a2.marka = "Fiat"
a1.bilgi_yaz()
a2.bilgi_yaz()

a3 = a1                        # yeni araba değil: aynı arabanın ikinci adı
a3.marka = "Toyota Corolla"
a1.bilgi_yaz()                 # a1 de değişti
