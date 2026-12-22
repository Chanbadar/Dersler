# =============================================================
#  NDP 8. Hafta - Araba örneği: GÖREV ÇÖZÜMLERİ (Python)
#  Çalıştırma (paket kökünde):  py -3 cozumler/python/araba_cozum.py
#  (macOS/Linux: python3 cozumler/python/araba_cozum.py)
#  8 adımın hepsi bu dosyada bir arada. Adım adım hâli: adimlar/
# =============================================================
from abc import ABC, abstractmethod


class SarjEdilebilir(ABC):              # sözleşme (arayüze en yakın yapı)
    @abstractmethod
    def sarj_et(self):
        pass


class Tasit(ABC):                       # soyut: doğrudan nesnesi üretilemez
    def __init__(self, marka):
        self.marka = marka
        self._hiz = 0                   # _ : "dışarıdan dokunma" işareti

    def hizlan(self, miktar):
        if miktar < 0:                  # GÖREV 2
            return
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
    def korna_cal(self):                # gövde yok: her taşıt kendisi yazar
        pass


class Araba(Tasit):
    def __init__(self, marka="Markasız"):   # varsayılan değer
        super().__init__(marka)

    def korna_cal(self):
        print(f"{self.marka}: Bip bip!")


class ElektrikliAraba(Araba, SarjEdilebilir):
    def __init__(self, marka, sarj):
        super().__init__(marka)
        self._sarj = sarj

    def sarj_goster(self):
        print(f"{self.marka} şarj: %{self._sarj}")

    def korna_cal(self):
        print(f"{self.marka}: Bip! (sessiz motor)")

    def sarj_et(self):
        self._sarj = 100
        print(f"{self.marka} şarj oldu: %{self._sarj}")


class Telefon(SarjEdilebilir):          # taşıt değil ama şarj edilebilir
    def __init__(self):
        self._sarj = 20

    def sarj_et(self):
        self._sarj = 100
        print(f"Telefon şarj oldu: %{self._sarj}")


class Kamyon(Tasit):                    # GÖREV 3
    def __init__(self, marka, yuk):
        super().__init__(marka)
        self._yuk = yuk

    def yuk_yaz(self):
        print(f"{self.marka} yük: {self._yuk} ton")

    def korna_cal(self):                # soyut metot: yazmak zorunlu
        print(f"{self.marka}: Düüüt!")


class Laptop(SarjEdilebilir):           # GÖREV 5
    def sarj_et(self):
        print("Laptop şarj oldu: %100")


# -------------------------------------------------------------
#  PROGRAM
# -------------------------------------------------------------
print("=== 1) Sınıf ve nesne ===")
a1 = Araba("Toyota")
a2 = Araba("Fiat")
a1.bilgi_yaz()
a2.bilgi_yaz()

print("=== 2) Yapıcı ===")
a0 = Araba()                            # marka verilmedi: "Markasız"
a0.bilgi_yaz()

print("=== 3) Metot ve referans ===")
a1.hizlan(50)                           # yalnızca a1 değişir
a1.bilgi_yaz()
a2.bilgi_yaz()
a3 = a1                                 # a3 ile a1 aynı arabayı gösterir
a3.hizlan(20)
a1.bilgi_yaz()                          # 70: a1 de etkilendi

print("=== 4) Sarmallama ===")
a1.hizlan(300)                          # sınır: en fazla 200
a1.bilgi_yaz()
a1.fren_yap(500)                        # sınır: en az 0
a1.bilgi_yaz()
# a1._hiz = -40   # Python engellemez! _ yalnızca bir uyarıdır.

print("=== 5) Kalıtım ===")
e1 = ElektrikliAraba("Togg", 80)
e1.hizlan(30)                           # Tasit'ten miras
e1.bilgi_yaz()                          # Tasit'ten miras
e1.sarj_goster()                        # yalnızca ElektrikliAraba'da var

print("=== 6) Çok biçimlilik ===")
garaj = [a1, a2, e1]
for arac in garaj:
    arac.korna_cal()                    # her nesne kendi kornasını çalar

print("=== 7) Soyut sınıf ===")
t = Araba("Opel")
t.hizlan(40)
t.bilgi_yaz()
t.korna_cal()
# x = Tasit("X")  # HATA (TypeError): soyut sınıftan nesne üretilemez

print("=== 8) Arayüz ===")
cihazlar = [e1, Telefon()]
for cihaz in cihazlar:
    cihaz.sarj_et()

# ===================== GÖREVLER =====================
print("=== Görev 1-2 ===")
r = Araba("Renault")
r.hizlan(120)
r.fren_yap(40)
r.bilgi_yaz()
r.hizlan(-50)                           # negatif: yok sayılmalı
r.bilgi_yaz()

print("=== Görev 3-4 ===")
k = Kamyon("Ford", 12)
k.yuk_yaz()
garaj.append(k)
for arac in garaj:
    arac.korna_cal()

print("=== Görev 5 ===")
cihazlar.append(Laptop())
for cihaz in cihazlar:
    cihaz.sarj_et()
