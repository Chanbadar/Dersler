# NDP 8. Hafta · Adım 6: Ezme (override) ve çok biçimlilik
# Çalıştırma: py -3 adimlar/python/adim6.py


class Araba:
    def __init__(self, marka):
        self.marka = marka
        self._hiz = 0               # _ : "dışarıdan dokunma" işareti

    def hizlan(self, miktar):
        self._hiz = self._hiz + miktar
        if self._hiz > 200:
            self._hiz = 200

    def fren_yap(self, miktar):
        self._hiz = self._hiz - miktar
        if self._hiz < 0:
            self._hiz = 0

    def bilgi_yaz(self):
        print(f"{self.marka} | hız: {self._hiz} km/s")

    def korna_cal(self):            # Python'da her metot ezilebilir
        print(f"{self.marka}: Bip bip!")


class ElektrikliAraba(Araba):
    def __init__(self, marka, sarj):
        super().__init__(marka)
        self._sarj = sarj

    def korna_cal(self):            # aynı adla yeniden yazıldı
        print(f"{self.marka}: Bip! (sessiz motor)")


garaj = [Araba("Toyota"), ElektrikliAraba("Togg", 80)]
for araba in garaj:
    araba.korna_cal()   # her nesne kendi kornasını çalar
