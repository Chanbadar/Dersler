using System.ComponentModel;
using System.Reflection;

[AttributeUsage(AttributeTargets.Property)]
public class FisAlaniAttribute : Attribute
{
    public string Baslik { get; }
    public int Sira { get; set; }
    public bool Goster { get; set; } = true;

    public FisAlaniAttribute(string baslik)
    {
        Baslik = baslik;
    }
}

public class Siparis
{
    [FisAlani("Kasiyer notu", Goster = false)]
    public string Not { get; set; } = "";

    [FisAlani("Tutar (TL)", Sira = 5)]
    public int Tutar => Menu.BoyFiyati(Boy) + Menu.EkstraFiyati(Ekstralar);

    [FisAlani("Ekstralar", Sira = 4)]
    public Ekstra Ekstralar { get; set; }

    [FisAlani("Boy", Sira = 3)]
    public Boy Boy { get; set; }

    [FisAlani("Müşteri", Sira = 2)]
    public string Musteri { get; set; } = "";

    [FisAlani("Sipariş no", Sira = 1)]
    public int No { get; set; }
}

public static class Fis
{
    public static string Ad(Enum d)
    {
        FieldInfo? alan = d.GetType().GetField(d.ToString());
        DescriptionAttribute? aciklama = alan?.GetCustomAttribute<DescriptionAttribute>();
        return aciklama?.Description ?? d.ToString();
    }

    public static void Yaz(object n)
    {
        var ozellikler = n.GetType()
            .GetProperties()
            .Select(p => new { Prop = p, Attr = p.GetCustomAttribute<FisAlaniAttribute>() })
            .Where(x => x.Attr != null && x.Attr.Goster)
            .OrderBy(x => x.Attr!.Sira);

        foreach (var item in ozellikler)
        {
            object? deger = item.Prop.GetValue(n);
            string metin = deger is Enum e ? Ad(e) : deger?.ToString() ?? "";
            Console.WriteLine($"{item.Attr!.Baslik}: {metin}");
        }
    }
}
