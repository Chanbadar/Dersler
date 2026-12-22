// =============================================================
//  NDP 8. Hafta - Araba örneği: TAM PROGRAM (C#)
//  Çalıştırma (paket kökünde):  dotnet run --project csharp
//  8 adımın hepsi bu dosyada bir arada. Adım adım hâli: adimlar/
// =============================================================

Console.OutputEncoding = System.Text.Encoding.UTF8;   // Türkçe karakterler için
Console.WriteLine("Öğrenci no: 16008122022");

Console.WriteLine("=== 1) Sınıf ve nesne ===");
Araba a1 = new Araba("Toyota");
Araba a2 = new Araba("Fiat");
a1.BilgiYaz();
a2.BilgiYaz();

Console.WriteLine("=== 2) Yapıcı ===");
Araba a0 = new Araba();         // parametresiz yapıcı: "Markasız"
a0.BilgiYaz();

Console.WriteLine("=== 3) Metot ve referans ===");
a1.Hizlan(50);                  // yalnızca a1 değişir
a1.BilgiYaz();
a2.BilgiYaz();
Araba a3 = a1;                  // a3 ile a1 aynı arabayı gösterir
a3.Hizlan(20);
a1.BilgiYaz();                  // 70: a1 de etkilendi

Console.WriteLine("=== 4) Sarmallama ===");
a1.Hizlan(300);                 // sınır: en fazla 200
a1.BilgiYaz();
a1.FrenYap(500);                // sınır: en az 0
a1.BilgiYaz();
// a1.hiz = -40;                // HATA: hiz private

Console.WriteLine("=== 5) Kalıtım ===");
ElektrikliAraba e1 = new ElektrikliAraba("Togg", 80);
e1.Hizlan(30);                  // Tasit'ten miras
e1.BilgiYaz();                  // Tasit'ten miras
e1.SarjGoster();                // yalnızca ElektrikliAraba'da var

Console.WriteLine("=== 6) Çok biçimlilik ===");
List<Tasit> garaj = new List<Tasit> { a1, a2, e1 };
foreach (Tasit arac in garaj)
{
    arac.KornaCal();            // her nesne kendi kornasını çalar
}

Console.WriteLine("=== 7) Soyut sınıf ===");
Tasit t = new Araba("Opel");    // değişken soyut tipte olabilir
t.Hizlan(40);
t.BilgiYaz();
t.KornaCal();
// Tasit x = new Tasit("X");    // HATA: soyut sınıftan nesne üretilemez

Console.WriteLine("=== 8) Arayüz ===");
List<ISarjEdilebilir> cihazlar = new List<ISarjEdilebilir> { e1, new Telefon() };
foreach (ISarjEdilebilir cihaz in cihazlar)
{
    cihaz.SarjEt();
}

Console.WriteLine("=== Ödev 1 ===");
Araba x = new Araba("Kia");
Araba y = x;
Araba z = new Araba("Kia");
y.Hizlan(120);
z.Hizlan(30);
x.Hizlan(100);
x.BilgiYaz();
y.BilgiYaz();
z.BilgiYaz();

Console.WriteLine("=== Ödev 2 ===");
Otobus o = new Otobus("Mercedes");
o.YolcuAl(22);    o.YolcuYaz();
o.YolcuAl(40);    o.YolcuYaz();
o.YolcuIndir(7);  o.YolcuYaz();
o.YolcuAl(-10);   o.YolcuYaz();
o.YolcuIndir(60); o.YolcuYaz();
garaj.Add(o);
foreach (Tasit arac in garaj)
{
    arac.KornaCal();
}

Console.WriteLine("=== Ödev 3 ===");
int gun = 4;
List<IKiralanabilir> kiraliklar = new List<IKiralanabilir> { o, e1, new Cadir() };
foreach (IKiralanabilir k in kiraliklar)
{
    k.KiraYaz(gun);
}

// -------------------------------------------------------------
//  SINIFLAR
// -------------------------------------------------------------

interface ISarjEdilebilir                   // sözleşme: "şarj edilebilen her şey"
{
    void SarjEt();
}

interface IKiralanabilir
{
    void KiraYaz(int gun);
}

abstract class Tasit                        // soyut: doğrudan nesnesi üretilemez
{
    protected string marka;                 // bu sınıf ve alt sınıflar
    private int hiz;                        // yalnızca bu sınıf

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

    public Araba() : this("Markasız")       // aşırı yükleme: ikinci yapıcı
    {
    }

    public override void KornaCal()
    {
        Console.WriteLine($"{marka}: Bip bip!");
    }
}

class ElektrikliAraba : Araba, ISarjEdilebilir, IKiralanabilir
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

    public override void KornaCal()
    {
        Console.WriteLine($"{marka}: Bip! (sessiz motor)");
    }

    public void SarjEt()
    {
        sarj = 100;
        Console.WriteLine($"{marka} şarj oldu: %{sarj}");
    }

    public void KiraYaz(int gun)
    {
        Console.WriteLine($"{marka}: {gun} gün = {gun * 800} TL");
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

class Otobus : Tasit, IKiralanabilir
{
    private int yolcu;

    public Otobus(string marka) : base(marka)
    {
        yolcu = 0;
    }

    public void YolcuAl(int sayi)
    {
        if (sayi < 0) return;
        yolcu += sayi;
        if (yolcu > 50) yolcu = 50;
    }

    public void YolcuIndir(int sayi)
    {
        if (sayi < 0) return;
        yolcu -= sayi;
        if (yolcu < 0) yolcu = 0;
    }

    public void YolcuYaz()
    {
        Console.WriteLine($"{marka} yolcu: {yolcu}/50");
    }

    public override void KornaCal()
    {
        Console.WriteLine($"{marka}: Döt döt!");
    }

    public void KiraYaz(int gun)
    {
        Console.WriteLine($"{marka}: {gun} gün = {gun * 1500} TL");
    }
}

class Cadir : IKiralanabilir
{
    public void KiraYaz(int gun)
    {
        Console.WriteLine($"Çadır: {gun} gün = {gun * 150} TL");
    }
}
