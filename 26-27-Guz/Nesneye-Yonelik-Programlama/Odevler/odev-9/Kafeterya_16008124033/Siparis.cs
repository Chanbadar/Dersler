using System.ComponentModel;
using System.Reflection;

[AttributeUsage(AttributeTargets.Property)]
public sealed class FisAlaniAttribute : Attribute {
    public string Baslik { get; }
    public int Sira { get; set; }
    public bool Goster { get; set; } = true;

    public FisAlaniAttribute(string baslik) => Baslik = baslik;
}

public class Siparis {
    [FisAlani("Kasiyer notu", Goster = false)]
    public string Not { get; set; } = string.Empty;

    [FisAlani("Tutar (TL)", Sira = 5)]
    public int Tutar => Menu.BoyFiyati(Boy) + Menu.EkstraFiyati(Ekstralar);

    [FisAlani("Boy", Sira = 3)]
    public Boy Boy { get; set; }

    [FisAlani("Sipariş no", Sira = 1)]
    public int No { get; set; }

    [FisAlani("Ekstralar", Sira = 4)]
    public Ekstra Ekstralar { get; set; }

    [FisAlani("Müşteri", Sira = 2)]
    public string Musteri { get; set; } = string.Empty;
}

public static class Fis {
    public static string Ad(Enum d) {
        MemberInfo[] uyeler = d.GetType().GetMember(d.ToString());
        if (uyeler.Length > 0) {
            var attr = uyeler[0].GetCustomAttribute<DescriptionAttribute>();
            if (attr != null)
                return attr.Description;
        }
        return d.ToString();
    }

    public static void Yaz(object n) {
        var liste = new List<(int sira, string baslik, PropertyInfo prop)>();
        foreach (PropertyInfo p in n.GetType().GetProperties()) {
            var attr = p.GetCustomAttribute<FisAlaniAttribute>();
            if (attr != null && attr.Goster)
                liste.Add((attr.Sira, attr.Baslik, p));
        }
        liste.Sort((a, b) => a.sira.CompareTo(b.sira));

        foreach (var (_, baslik, prop) in liste) {
            object? val = prop.GetValue(n);
            string cikti = val is Enum enumVal ? Ad(enumVal) : val?.ToString() ?? "";
            Console.WriteLine($"{baslik}: {cikti}");
        }
    }
}
