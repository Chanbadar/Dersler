# NDP 8. Hafta · Adım 2: Alan, iki nesne ve referans
# Çalıştırma: ruby adimlar/ruby/adim2.rb

class Araba
  attr_accessor :marka         # @marka için okuma ve yazma metodu üretir

  def bilgi_yaz
    puts "Marka: #{@marka}"
  end
end

a1 = Araba.new
a1.marka = "Toyota"
a2 = Araba.new
a2.marka = "Fiat"
a1.bilgi_yaz
a2.bilgi_yaz

a3 = a1                        # yeni araba değil: aynı arabanın ikinci adı
a3.marka = "Toyota Corolla"
a1.bilgi_yaz                   # a1 de değişti
