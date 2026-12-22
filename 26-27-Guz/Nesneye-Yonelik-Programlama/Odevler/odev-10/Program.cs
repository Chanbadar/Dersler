Console.WriteLine("=== 1. Aşama ===");
Console.WriteLine($"Yok: {Odeme(1000, Yok)}");
Console.WriteLine($"Öğrenci: {Odeme(1000, Ogrenci)}");
Console.WriteLine($"Sadık: {Odeme(1000, Sadik)}");

Indirim secili = Ogrenci;
secili = Sadik;
Console.WriteLine($"Seçili: {secili.Invoke(2000)}");

// 1. Aşama - İmza Uyumu Denemeleri
Indirim k1 = Kampanya;
Indirim k2 = Yuvarla;
// Indirim k3 = Yarim;   // CS0407: 'double Yarim(int)' dönüş tipi uyumsuz
// Indirim k4 = Topla;   // CS0123: 'Topla' imzası 'Indirim' ile uyuşmuyor (2 parametre)
// Indirim k5 = Yaz;     // CS0407: 'void Yaz(int)' dönüş tipi uyumsuz
// Indirim k6 = Uzunluk; // CS0123: 'Uzunluk' imzası 'Indirim' ile uyuşmuyor (string parametre)
_ = k1;
_ = k2;

Console.WriteLine();
Console.WriteLine("=== 2. Aşama ===");
Console.WriteLine($"Lambda ile öğrenci: {OdemeHazir(1000, t => t * 90 / 100)}");

Action<string>? bildir = Sms;
bildir += Eposta;
bildir += Gunluk;
bildir("66A");
Console.WriteLine($"Listede: {bildir.GetInvocationList().Length}");

bildir -= Eposta;
bildir?.Invoke("66B");

bildir -= Sms;
bildir -= Gunluk;
bildir?.Invoke("66C");
if (bildir == null)
{
    Console.WriteLine("Liste boş");
}

Func<int, int> kural = t => t - 100;
kural += t => t * 2;
Console.WriteLine(kural(1000));

Console.WriteLine();
Console.WriteLine("=== 3. Aşama ===");
var servis = new Servis(saat => saat * 500);
servis.BakimBitti += SmsGonder;
servis.BakimBitti += KayitDus;
servis.FaturaHazir += FaturaYaz;

servis.Tamamla("66A", 2);
servis.BakimBitti -= SmsGonder;
servis.Tamamla("66B", 3);

// 3. Aşama - Derleme Deneyleri
// servis.BakimBitti += KmYaz;          // CS0123: KmYaz imzası Action<string> ile uyuşmuyor
// servis.BakimBitti += SmsGonder();    // CS7036 (argüman eksik) ve CS0029 (void -> Action<string>)
// servis.BakimBitti = null;            // CS0070: event dışarıdan atanamaz
// servis.BakimBitti("66C");            // CS0070: event dışarıdan doğrudan çağrılamaz
// servis.FaturaHazir += (s, e) => Console.WriteLine(e.Tutar); // Derlenir (yorumda tutuldu)

Console.WriteLine();
Console.WriteLine("=== Çağrı Listesi İzleme ===");
Action<string>? a = Sms;
a += Gunluk;
a += Sms;
a -= Sms;
a?.Invoke("66D");

// --- Tür ve Metot Tanımları ---
public delegate int Indirim(int tutar);

public class FaturaBilgisi : EventArgs
{
    public string Plaka { get; }
    public int Tutar { get; }

    public FaturaBilgisi(string plaka, int tutar)
    {
        Plaka = plaka;
        Tutar = tutar;
    }
}

public class Servis
{
    private readonly Func<int, int> _ucret;

    public event Action<string>? BakimBitti;
    public event EventHandler<FaturaBilgisi>? FaturaHazir;

    public Servis(Func<int, int> ucret)
    {
        _ucret = ucret;
    }

    public void Tamamla(string plaka, int saat)
    {
        Console.WriteLine($"Bakım tamamlandı: {plaka}");
        BakimBitti?.Invoke(plaka);

        int tutar = _ucret(saat);
        FaturaHazir?.Invoke(this, new FaturaBilgisi(plaka, tutar));
    }
}

partial class Program
{
    // 1. Aşama Metotları
    static int Yok(int tutar) => tutar;
    static int Ogrenci(int tutar) => tutar * 90 / 100;
    static int Sadik(int tutar) => tutar - 150;
    static int Odeme(int tutar, Indirim kural) => kural(tutar);

    // İmza uyumu test metotları
    static int Kampanya(int tutar) => tutar - 50;
    static int Yuvarla(int t) => t / 10 * 10;
    static double Yarim(int tutar) => tutar / 2.0;
    static int Topla(int a, int b) => a + b;
    static void Yaz(int tutar) => Console.WriteLine(tutar);
    static int Uzunluk(string s) => s.Length;

    // 2. Aşama Metotları
    static int OdemeHazir(int tutar, Func<int, int> kural) => kural(tutar);
    static void Sms(string plaka) => Console.WriteLine($"SMS: {plaka}");
    static void Eposta(string plaka) => Console.WriteLine($"E-posta: {plaka}");
    static void Gunluk(string plaka) => Console.WriteLine($"Günlük: {plaka}");

    // 3. Aşama Olay İşleyicileri ve Yardımcı Metot
    static void SmsGonder(string plaka) => Console.WriteLine($"SMS: {plaka}");
    static void KayitDus(string plaka) => Console.WriteLine($"Kayıt: {plaka}");
    static void FaturaYaz(object? sender, FaturaBilgisi e) =>
        Console.WriteLine($"Fatura: {e.Plaka} {e.Tutar} TL (Gönderen: {sender?.GetType().Name})");
    static void KmYaz(int km) => Console.WriteLine($"Km: {km}");
}
