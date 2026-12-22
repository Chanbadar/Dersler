# NDP 8. Hafta · Adım 4: Erişim ve sarmallama
# Çalıştırma: py -3 adimlar/python/adim4.py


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


a1 = Araba("Toyota")
a1.hizlan(50)
a1.bilgi_yaz()
a1.hizlan(300)      # sınır: en fazla 200
a1.bilgi_yaz()
a1.fren_yap(500)    # sınır: en az 0
a1.bilgi_yaz()
# a1._hiz = -40     # Python engellemez! _ yalnızca bir uyarıdır.
