// NDP 8. Hafta · Adım 8: Arayüz (interface)
// Çalıştırma: dotnet run --project adimlar/csharp/adim8

Console.OutputEncoding = System.Text.Encoding.UTF8;

List<ISarjEdilebilir> cihazlar = new List<ISarjEdilebilir>
{
    new ElektrikliAraba("Togg", 80),
    new Telefon()
};
foreach (ISarjEdilebilir cihaz in cihazlar)
{
    cihaz.SarjEt();
}

interface ISarjEdilebilir                   // sözleşme
{
    void SarjEt();
}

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

    public override void KornaCal()
    {
        Console.WriteLine($"{marka}: Bip bip!");
    }
}

class ElektrikliAraba : Araba, ISarjEdilebilir
{
    private int sarj;

    public ElektrikliAraba(string marka, int sarj) : base(marka)
    {
        this.sarj = sarj;
    }

    public override void KornaCal()
    {
        Console.WriteLine($"{marka}: Bip! (sessiz motor)");
    }

    public void SarjEt()
    {
        sarj = 100;
        Console.WriteLine($"{marka} şarj oldu: %{sarj}");
    }
}

class Telefon : ISarjEdilebilir             // taşıt değil ama şarj edilebilir
{
    private int sarj = 20;

    public void SarjEt()
    {
        sarj = 100;
        Console.WriteLine($"Telefon şarj oldu: %{sarj}");
    }
}
