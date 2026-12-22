# NDP 8. Hafta · Adım 7: Soyut sınıf (Ruby yaklaşımı)
# Çalıştırma: ruby adimlar/ruby/adim7.rb

class Tasit                      # Ruby'de abstract kelimesi yok
  def initialize(marka)
    @marka = marka
    @hiz = 0
  end

  def hizlan(miktar)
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

  def korna_cal                  # alt sınıf yazmazsa hata fırlatılır
    raise NotImplementedError, "#{self.class} korna_cal metodunu yazmalı"
  end
end

class Araba < Tasit
  def korna_cal                  # yazmak zorunlu
    puts "#{@marka}: Bip bip!"
  end
end

t = Araba.new("Opel")
t.hizlan(40)
t.bilgi_yaz
t.korna_cal
# Tasit.new("X").korna_cal   # HATA (NotImplementedError)
