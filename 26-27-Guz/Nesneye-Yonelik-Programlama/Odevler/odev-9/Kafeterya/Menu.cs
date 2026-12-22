using System.ComponentModel;

public enum Boy
{
    [Description("Küçük")]
    Kucuk,

    [Description("Orta")]
    Orta,

    [Description("Büyük")]
    Buyuk
}

[Flags]
public enum Ekstra
{
    Yok = 0,
    Sut = 1,
    Seker = 2,
    Krema = 4,
    Buz = 8,
    Karamel = 16
}

public static class Menu
{
    public static int BoyFiyati(Boy b) => b switch
    {
        Boy.Kucuk => 40,
        Boy.Orta => 55,
        Boy.Buyuk => 70,
        _ => throw new ArgumentOutOfRangeException(nameof(b))
    };

    public static int EkstraFiyati(Ekstra e)
    {
        int toplam = 0;
        if (e.HasFlag(Ekstra.Sut)) toplam += 10;
        if (e.HasFlag(Ekstra.Seker)) toplam += 10;
        if (e.HasFlag(Ekstra.Krema)) toplam += 10;
        if (e.HasFlag(Ekstra.Buz)) toplam += 10;
        if (e.HasFlag(Ekstra.Karamel)) toplam += 15;
        return toplam;
    }

    public static bool BoyOku(string metin, out Boy boy)
    {
        return Enum.TryParse(metin, true, out boy) && Enum.IsDefined(boy);
    }
}
