# NDP 8. Hafta · Adım 3: Yapıcı (constructor) ve varsayılan değer
# Çalıştırma: ruby adimlar/ruby/adim3.rb

class Araba
  def initialize(marka = "Markasız")   # yapıcı + varsayılan değer
    @marka = marka
  end

  def bilgi_yaz
    puts "Marka: #{@marka}"
  end
end

a1 = Araba.new("Toyota")
a2 = Araba.new                 # marka verilmedi: "Markasız"
a1.bilgi_yaz
a2.bilgi_yaz
