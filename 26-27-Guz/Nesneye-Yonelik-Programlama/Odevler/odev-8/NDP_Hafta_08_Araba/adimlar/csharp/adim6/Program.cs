// NDP 8. Hafta · Adım 6: virtual, override ve çok biçimlilik
// Çalıştırma: dotnet run --project adimlar/csharp/adim6

Console.OutputEncoding = System.Text.Encoding.UTF8;

List<Araba> garaj = new List<Araba>
{
    new Araba("Toyota"),
    new ElektrikliAraba("Togg", 80)
};
foreach (Araba araba in garaj)
{
    araba.KornaCal();   // her nesne kendi kornasını çalar
}

class Araba
{
    protected string marka;     // bu sınıf ve alt sınıflar
    private int hiz;            // yalnızca bu sınıf

    public Araba(string marka)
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

    public virtual void KornaCal()          // alt sınıf değiştirebilir
    {
        Console.WriteLine($"{marka}: Bip bip!");
    }
}

class ElektrikliAraba : Araba
{
    private int sarj;

    public ElektrikliAraba(string marka, int sarj) : base(marka)
    {
        this.sarj = sarj;
    }

    public override void KornaCal()         // yeniden yazıldı
    {
        Console.WriteLine($"{marka}: Bip! (sessiz motor)");
    }
}
