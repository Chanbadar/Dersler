// NDP 8. Hafta · Adım 5: Kalıtım
// Çalıştırma: dotnet run --project adimlar/csharp/adim5

Console.OutputEncoding = System.Text.Encoding.UTF8;

ElektrikliAraba e1 = new ElektrikliAraba("Togg", 80);
e1.Hizlan(30);      // Araba'dan miras
e1.BilgiYaz();      // Araba'dan miras
e1.SarjGoster();    // yalnızca ElektrikliAraba'da var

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
}

class ElektrikliAraba : Araba
{
    private int sarj;

    public ElektrikliAraba(string marka, int sarj) : base(marka)
    {
        this.sarj = sarj;
    }

    public void SarjGoster()
    {
        Console.WriteLine($"{marka} şarj: %{sarj}");
    }
}
