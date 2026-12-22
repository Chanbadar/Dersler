# =============================================================
#  NDP 8. Hafta - Araba örneği: GÖREV ÇÖZÜMLERİ (Ruby)
#  Çalıştırma (paket kökünde):  ruby cozumler/ruby/araba_cozum.rb
#  8 adımın hepsi bu dosyada bir arada. Adım adım hâli: adimlar/
# =============================================================

class Tasit                           # Ruby'de abstract kelimesi yok
  def initialize(marka)
    @marka = marka                    # @ : nesnenin alanı (dışarıya kapalı)
    @hiz = 0
  end

  def hizlan(miktar)
    return if miktar < 0              # GÖREV 2
    @hiz = @hiz + miktar
    @hiz = 200 if @hiz > 200
  end

  def fren_yap(miktar)
    @hiz = @hiz - miktar
    @hiz = 0 if @hiz < 0
  end

  def bilgi_yaz
    puts "#{@marka} | hız: #{@hiz} km/s"
  end

  def korna_cal                       # alt sınıf yazmazsa hata fırlatılır
    raise NotImplementedError, "#{self.class} korna_cal metodunu yazmalı"
  end
end

class Araba < Tasit                   # < : "Tasit'ten türer"
  def initialize(marka = "Markasız")  # varsayılan değer
    super(marka)
  end

  def korna_cal
    puts "#{@marka}: Bip bip!"
  end
end

class ElektrikliAraba < Araba
  def initialize(marka, sarj)
    super(marka)
    @sarj = sarj
  end

  def sarj_goster
    puts "#{@marka} şarj: %#{@sarj}"
  end

  def korna_cal                       # override: aynı adla yeniden yaz
    puts "#{@marka}: Bip! (sessiz motor)"
  end

  def sarj_et
    @sarj = 100
    puts "#{@marka} şarj oldu: %#{@sarj}"
  end
end

class Telefon                         # interface yok: sarj_et olması yeterli
  def initialize
    @sarj = 20
  end

  def sarj_et
    @sarj = 100
    puts "Telefon şarj oldu: %#{@sarj}"
  end
end

class Kamyon < Tasit                  # GÖREV 3
  def initialize(marka, yuk)
    super(marka)
    @yuk = yuk
  end

  def yuk_yaz
    puts "#{@marka} yük: #{@yuk} ton"
  end

  def korna_cal                       # yazmazsak NotImplementedError
    puts "#{@marka}: Düüüt!"
  end
end

class Laptop                          # GÖREV 5
  def sarj_et
    puts "Laptop şarj oldu: %100"
  end
end

# -------------------------------------------------------------
#  PROGRAM
# -------------------------------------------------------------
puts "=== 1) Sınıf ve nesne ==="
a1 = Araba.new("Toyota")
a2 = Araba.new("Fiat")
a1.bilgi_yaz
a2.bilgi_yaz

puts "=== 2) Yapıcı ==="
a0 = Araba.new                        # marka verilmedi: "Markasız"
a0.bilgi_yaz

puts "=== 3) Metot ve referans ==="
a1.hizlan(50)                         # yalnızca a1 değişir
a1.bilgi_yaz
a2.bilgi_yaz
a3 = a1                               # a3 ile a1 aynı arabayı gösterir
a3.hizlan(20)
a1.bilgi_yaz                          # 70: a1 de etkilendi

puts "=== 4) Sarmallama ==="
a1.hizlan(300)                        # sınır: en fazla 200
a1.bilgi_yaz
a1.fren_yap(500)                      # sınır: en az 0
a1.bilgi_yaz
# a1.hiz = -40    # HATA: NoMethodError (dışarıya açık değil)

puts "=== 5) Kalıtım ==="
e1 = ElektrikliAraba.new("Togg", 80)
e1.hizlan(30)                         # Tasit'ten miras
e1.bilgi_yaz                          # Tasit'ten miras
e1.sarj_goster                        # yalnızca ElektrikliAraba'da var

puts "=== 6) Çok biçimlilik ==="
garaj = [a1, a2, e1]
garaj.each do |arac|
  arac.korna_cal                      # her nesne kendi kornasını çalar
end

puts "=== 7) Soyut sınıf ==="
t = Araba.new("Opel")
t.hizlan(40)
t.bilgi_yaz
t.korna_cal
# Tasit.new("X").korna_cal   # HATA (NotImplementedError)

puts "=== 8) Arayüz ==="
cihazlar = [e1, Telefon.new]
cihazlar.each do |cihaz|
  cihaz.sarj_et
end

# ===================== GÖREVLER =====================
puts "=== Görev 1-2 ==="
r = Araba.new("Renault")
r.hizlan(120)
r.fren_yap(40)
r.bilgi_yaz
r.hizlan(-50)                         # negatif: yok sayılmalı
r.bilgi_yaz

puts "=== Görev 3-4 ==="
k = Kamyon.new("Ford", 12)
k.yuk_yaz
garaj << k
garaj.each do |arac|
  arac.korna_cal
end

puts "=== Görev 5 ==="
cihazlar << Laptop.new
cihazlar.each do |cihaz|
  cihaz.sarj_et
end
