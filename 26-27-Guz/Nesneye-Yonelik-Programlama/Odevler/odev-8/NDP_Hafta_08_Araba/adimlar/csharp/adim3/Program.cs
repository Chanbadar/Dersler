// NDP 8. Hafta · Adım 3: Yapıcı (constructor) ve aşırı yükleme
// Çalıştırma: dotnet run --project adimlar/csharp/adim3

Console.OutputEncoding = System.Text.Encoding.UTF8;

Araba a1 = new Araba("Toyota");
Araba a2 = new Araba();        // parametresiz yapıcı
a1.BilgiYaz();
a2.BilgiYaz();

class Araba
{
    public string marka;

    public Araba(string marka)          // yapıcı: nesne doğarken çalışır
    {
        this.marka = marka;
    }

    public Araba() : this("Markasız")   // ikinci yapıcı (aşırı yükleme)
    {
    }

    public void BilgiYaz()
    {
        Console.WriteLine($"Marka: {marka}");
    }
}
