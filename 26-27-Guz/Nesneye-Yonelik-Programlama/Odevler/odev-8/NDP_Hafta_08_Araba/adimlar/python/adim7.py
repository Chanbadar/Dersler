# NDP 8. Hafta · Adım 7: Soyut sınıf (ABC)
# Çalıştırma: py -3 adimlar/python/adim7.py
from abc import ABC, abstractmethod


class Tasit(ABC):                   # soyut sınıf
    def __init__(self, marka):
        self.marka = marka
        self._hiz = 0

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

    @abstractmethod
    def korna_cal(self):            # gövde yok: her taşıt kendisi yazar
        pass


class Araba(Tasit):
    def korna_cal(self):            # yazmak zorunlu
        print(f"{self.marka}: Bip bip!")


t = Araba("Opel")
t.hizlan(40)
t.bilgi_yaz()
t.korna_cal()
# x = Tasit("X")    # HATA (TypeError): soyut sınıftan nesne üretilemez
