using System.Text;

// Türkçe karakterlerin terminalde doğru görünmesi için.
Console.OutputEncoding = Encoding.UTF8;

// Kendi öğrenci numaranızı yazın. Bu satır her çıktıda görünmelidir.
Console.WriteLine("Öğrenci no: 16008122022");

// Kişisel değerleriniz: r, öğrenci numaranızın son rakamıdır.
// Ödev föyündeki formüllere göre 0 yerine kendi sayılarınızı yazın.
int A = 4;   // A = r + 2
int S = 7;   // S = r + 5
int N = 102; // N = 100 + r

Console.WriteLine("=== Ödev 1 ===");
BardakS s1 = new BardakS();
s1.Ml = 200;
BardakS s2 = s1;
s2.Ml = 300;
BardakC c1 = new BardakC();
c1.Ml = 200;
BardakC c2 = c1;
c2.Ml = 300;
Islem.Doldur(s1);
Islem.Doldur(c1);
Console.WriteLine(s1.Ml);       // satır 1
Console.WriteLine(s2.Ml);       // satır 2
Console.WriteLine(c1.Ml);       // satır 3
Islem.DoldurRef(ref s1);
Console.WriteLine(s1.Ml);       // satır 4
BardakS[] dizi = new BardakS[3];
Console.WriteLine(dizi[1].Ml);  // satır 5

Console.WriteLine("=== Ödev 2 ===");
Ekstra secim = Ekstra.Sut | Ekstra.Krema;  // tablodaki ekstralarınız
Console.WriteLine(secim);
Console.WriteLine((int)secim);
Console.WriteLine(secim.HasFlag(Ekstra.Krema));
secim |= Ekstra.Seker;
secim &= ~Ekstra.Sut;
Console.WriteLine(secim);
Console.WriteLine(Menu.BoyFiyati(Boy.Orta) + Menu.EkstraFiyati(secim));
foreach (string g in new[] { "orta", "BUYUK", "2", "7", "dev" })
{
    if (Menu.BoyOku(g, out Boy b))
        Console.WriteLine($"Geçerli: {b}");
    else
        Console.WriteLine($"Geçersiz: {g}");
}

Console.WriteLine("=== Ödev 3 ===");
Urun u = new Urun("Simit", S);
SatisDene(u, A.ToString());
SatisDene(u, "4");
SatisDene(u, "0");
SatisDene(u, "iki");
try
{
    _ = new Urun(" ", 5);
}
catch (ArgumentException ex)
{
    Console.WriteLine(ex.GetType().Name);
}

Console.WriteLine("=== Ödev 4 ===");
Siparis sp = new Siparis
{
    No = N, Musteri = "Zeynep", Boy = Boy.Buyuk,
    Ekstralar = secim, Not = "Kart ile ödendi"
};
Fis.Yaz(sp);
Console.WriteLine(Fis.Ad((Boy)7));
Console.WriteLine(typeof(Siparis).GetProperties().Length);

// SatisDene gibi yardımcı metotları dosyanın en altına, bu satırdan sonra yazın.
static void SatisDene(Urun u, string metin)
{
    try
    {
        int adet = int.Parse(metin);
        u.Sat(adet);
        Console.WriteLine($"Satıldı: {adet}");
    }
    catch (FormatException)
    {
        Console.WriteLine($"Sayı değil: {metin}");
    }
    catch (StokYetersizException ex)
    {
        Console.WriteLine(ex.Message);
    }
    catch (ArgumentOutOfRangeException ex)
    {
        Console.WriteLine($"Geçersiz adet ({ex.ParamName})");
    }
    finally
    {
        Console.WriteLine($"Kalan stok: {u.Stok}");
    }
}
