# NDP 8. Hafta · Adım 4: Erişim ve sarmallama
# Çalıştırma: ruby adimlar/ruby/adim4.rb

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

a1 = Araba.new("Toyota")
a1.hizlan(50)
a1.bilgi_yaz
a1.hizlan(300)      # sınır: en fazla 200
a1.bilgi_yaz
a1.fren_yap(500)    # sınır: en az 0
a1.bilgi_yaz
# a1.hiz = -40      # HATA: NoMethodError (dışarıya açık değil)
