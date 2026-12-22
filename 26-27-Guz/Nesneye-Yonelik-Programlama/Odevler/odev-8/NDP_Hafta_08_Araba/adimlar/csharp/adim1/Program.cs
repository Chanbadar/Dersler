// NDP 8. Hafta · Adım 1: Sınıf, nesne ve metot
// Çalıştırma: dotnet run --project adimlar/csharp/adim1

Console.OutputEncoding = System.Text.Encoding.UTF8;

Araba a = new Araba();   // nesne oluştur
a.KornaCal();            // nesnenin metodunu çağır

class Araba
{
    public void KornaCal()
    {
        Console.WriteLine("Bip bip!");
    }
}
