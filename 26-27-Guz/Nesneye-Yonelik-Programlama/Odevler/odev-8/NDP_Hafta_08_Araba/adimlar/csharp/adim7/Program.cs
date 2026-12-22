// NDP 8. Hafta · Adım 7: Soyut sınıf (abstract)
// Çalıştırma: dotnet run --project adimlar/csharp/adim7

Console.OutputEncoding = System.Text.Encoding.UTF8;

Tasit t = new Araba("Opel");   // değişken soyut tipte olabilir
t.Hizlan(40);
t.BilgiYaz();
t.KornaCal();
// Tasit x = new Tasit("X");   // HATA: soyut sınıftan nesne üretilemez

abstract class Tasit
{
    protected string marka;
    private int hiz;

    public Tasit(string marka)
    {
        this.marka = marka;
        hiz = 0;
    }

    public void Hizlan(int miktar)
    {
        hiz = hiz + miktar;
        if (hiz > 200) hiz = 200;
    }

    public void FrenYap(int miktar)
    {
        hiz = hiz - miktar;
        if (hiz < 0) hiz = 0;
    }

    public void BilgiYaz()
    {
        Console.WriteLine($"{marka} | hız: {hiz} km/s");
    }

    public abstract void KornaCal();        // gövde yok: her taşıt kendisi yazar
}

class Araba : Tasit
{
    public Araba(string marka) : base(marka)
    {
    }

    public override void KornaCal()         // yazmak zorunlu
    {
        Console.WriteLine($"{marka}: Bip bip!");
    }
}
