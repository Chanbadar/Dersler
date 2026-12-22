// NDP 8. Hafta · Adım 2: Alan, iki nesne ve referans
// Çalıştırma: dotnet run --project adimlar/csharp/adim2

Console.OutputEncoding = System.Text.Encoding.UTF8;

Araba a1 = new Araba();
a1.marka = "Toyota";
Araba a2 = new Araba();
a2.marka = "Fiat";
a1.BilgiYaz();
a2.BilgiYaz();

Araba a3 = a1;                 // yeni araba değil: aynı arabanın ikinci adı
a3.marka = "Toyota Corolla";
a1.BilgiYaz();                 // a1 de değişti

class Araba
{
    public string marka = "";  // alan: her nesnenin kendi markası

    public void BilgiYaz()
    {
        Console.WriteLine($"Marka: {marka}");
    }
}
