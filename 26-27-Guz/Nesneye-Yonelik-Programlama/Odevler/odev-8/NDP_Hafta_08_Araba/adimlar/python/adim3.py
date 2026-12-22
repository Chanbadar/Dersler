# NDP 8. Hafta · Adım 3: Yapıcı (constructor) ve varsayılan değer
# Çalıştırma: py -3 adimlar/python/adim3.py


class Araba:
    def __init__(self, marka="Markasız"):   # yapıcı + varsayılan değer
        self.marka = marka

    def bilgi_yaz(self):
        print(f"Marka: {self.marka}")


a1 = Araba("Toyota")
a2 = Araba()                   # marka verilmedi: "Markasız"
a1.bilgi_yaz()
a2.bilgi_yaz()
