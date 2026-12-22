// =============================================================
//  NDP 8. Hafta - Araba örneği: GÖREV ÇÖZÜMLERİ (C#)
//  Çalıştırma (paket kökünde):  dotnet run --project cozumler/csharp
//  8 adımın hepsi bu dosyada bir arada. Adım adım hâli: adimlar/
// =============================================================

Console.OutputEncoding = System.Text.Encoding.UTF8;   // Türkçe karakterler için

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

// ===================== GÖREVLER =====================
Console.WriteLine("=== Görev 1-2 ===");
Araba r = new Araba("Renault");
r.Hizlan(120);
r.FrenYap(40);
r.BilgiYaz();
r.Hizlan(-50);                  // negatif: yok sayılmalı
r.BilgiYaz();

Console.WriteLine("=== Görev 3-4 ===");
Kamyon k = new Kamyon("Ford", 12);
k.YukYaz();
garaj.Add(k);
foreach (Tasit arac in garaj)
{
    arac.KornaCal();
}

Console.WriteLine("=== Görev 5 ===");
cihazlar.Add(new Laptop());
foreach (ISarjEdilebilir cihaz in cihazlar)
{
    cihaz.SarjEt();
}

// -------------------------------------------------------------
//  SINIFLAR
// -------------------------------------------------------------

interface ISarjEdilebilir                   // sözleşme: "şarj edilebilen her şey"
{
    void SarjEt();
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
        if (miktar < 0) return;             // GÖREV 2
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

class ElektrikliAraba : Araba, ISarjEdilebilir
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

// GÖREV 3: Tasit'ten türeyen Kamyon
class Kamyon : Tasit
{
    private int yuk;

    public Kamyon(string marka, int yuk) : base(marka)
    {
        this.yuk = yuk;
    }

    public void YukYaz()
    {
        Console.WriteLine($"{marka} yük: {yuk} ton");
    }

    public override void KornaCal()         // abstract: yazmak zorunlu
    {
        Console.WriteLine($"{marka}: Düüüt!");
    }
}

// GÖREV 5: taşıt değil ama şarj edilebilir
class Laptop : ISarjEdilebilir
{
    public void SarjEt()
    {
        Console.WriteLine("Laptop şarj oldu: %100");
    }
}
