# NDP 8. Hafta · Adım 5: Kalıtım
# Çalıştırma: py -3 adimlar/python/adim5.py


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


class ElektrikliAraba(Araba):
    def __init__(self, marka, sarj):
        super().__init__(marka)
        self._sarj = sarj

    def sarj_goster(self):
        print(f"{self.marka} şarj: %{self._sarj}")


e1 = ElektrikliAraba("Togg", 80)
e1.hizlan(30)       # Araba'dan miras
e1.bilgi_yaz()      # Araba'dan miras
e1.sarj_goster()    # yalnızca ElektrikliAraba'da var
