# NDP 8. Hafta · Adım 8: Arayüz (ABC ile sözleşme)
# Çalıştırma: py -3 adimlar/python/adim8.py
from abc import ABC, abstractmethod


class SarjEdilebilir(ABC):          # sözleşme
    @abstractmethod
    def sarj_et(self):
        pass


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
    def korna_cal(self):
        print(f"{self.marka}: Bip bip!")


class ElektrikliAraba(Araba, SarjEdilebilir):
    def __init__(self, marka, sarj):
        super().__init__(marka)
        self._sarj = sarj

    def korna_cal(self):
        print(f"{self.marka}: Bip! (sessiz motor)")

    def sarj_et(self):
        self._sarj = 100
        print(f"{self.marka} şarj oldu: %{self._sarj}")


class Telefon(SarjEdilebilir):      # taşıt değil ama şarj edilebilir
    def __init__(self):
        self._sarj = 20

    def sarj_et(self):
        self._sarj = 100
        print(f"Telefon şarj oldu: %{self._sarj}")


cihazlar = [ElektrikliAraba("Togg", 80), Telefon()]
for cihaz in cihazlar:
    cihaz.sarj_et()
