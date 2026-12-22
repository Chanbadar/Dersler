// NDP 8. Hafta · Adım 4: Erişim belirteçleri ve sarmallama
// Çalıştırma: dotnet run --project adimlar/csharp/adim4

Console.OutputEncoding = System.Text.Encoding.UTF8;

Araba a1 = new Araba("Toyota");
a1.Hizlan(50);
a1.BilgiYaz();
a1.Hizlan(300);     // sınır: en fazla 200
a1.BilgiYaz();
a1.FrenYap(500);    // sınır: en az 0
a1.BilgiYaz();
// a1.hiz = -40;    // HATA: hiz private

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
