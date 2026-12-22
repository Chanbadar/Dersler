# NDP 8. Hafta · Adım 8: Ortak davranış (duck typing)
# Çalıştırma: ruby adimlar/ruby/adim8.rb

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
  def korna_cal
    puts "#{@marka}: Bip bip!"
  end
end

class ElektrikliAraba < Araba
  def initialize(marka, sarj)
    super(marka)
    @sarj = sarj
  end

  def korna_cal
    puts "#{@marka}: Bip! (sessiz motor)"
  end

  def sarj_et
    @sarj = 100
    puts "#{@marka} şarj oldu: %#{@sarj}"
  end
end

class Telefon                    # interface yok: sarj_et metodu olması yeterli
  def initialize
    @sarj = 20
  end

  def sarj_et
    @sarj = 100
    puts "Telefon şarj oldu: %#{@sarj}"
  end
end

cihazlar = [ElektrikliAraba.new("Togg", 80), Telefon.new]
cihazlar.each do |cihaz|
  cihaz.sarj_et
end
