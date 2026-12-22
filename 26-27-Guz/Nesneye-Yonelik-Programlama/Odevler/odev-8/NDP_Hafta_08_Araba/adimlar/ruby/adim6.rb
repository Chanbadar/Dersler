# NDP 8. Hafta · Adım 6: Ezme (override) ve çok biçimlilik
# Çalıştırma: ruby adimlar/ruby/adim6.rb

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

  def korna_cal                  # Ruby'de her metot ezilebilir
    puts "#{@marka}: Bip bip!"
  end
end

class ElektrikliAraba < Araba
  def initialize(marka, sarj)
    super(marka)
    @sarj = sarj
  end

  def korna_cal                  # aynı adla yeniden yazıldı
    puts "#{@marka}: Bip! (sessiz motor)"
  end
end

garaj = [Araba.new("Toyota"), ElektrikliAraba.new("Togg", 80)]
garaj.each do |araba|
  araba.korna_cal   # her nesne kendi kornasını çalar
end
