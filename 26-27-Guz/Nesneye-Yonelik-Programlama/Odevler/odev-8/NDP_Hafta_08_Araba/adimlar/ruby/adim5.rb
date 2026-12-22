# NDP 8. Hafta · Adım 5: Kalıtım
# Çalıştırma: ruby adimlar/ruby/adim5.rb

class Araba
  def initialize(marka)
    @marka = marka               # @ ile başlayan alanlar dışarıya kapalı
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
end

class ElektrikliAraba < Araba
  def initialize(marka, sarj)
    super(marka)
    @sarj = sarj
  end

  def sarj_goster
    puts "#{@marka} şarj: %#{@sarj}"
  end
end

e1 = ElektrikliAraba.new("Togg", 80)
e1.hizlan(30)       # Araba'dan miras
e1.bilgi_yaz        # Araba'dan miras
e1.sarj_goster      # yalnızca ElektrikliAraba'da var
