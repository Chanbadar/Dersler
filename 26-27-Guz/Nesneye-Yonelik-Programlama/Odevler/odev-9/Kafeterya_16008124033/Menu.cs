using System.ComponentModel;

public enum Boy {
    [Description("Küçük")] Kucuk,
    [Description("Orta")] Orta,
    [Description("Büyük")] Buyuk
}

[Flags]
public enum Ekstra {
    Yok = 0,
    Sut = 1,
    Seker = 2,
    Krema = 4,
    Buz = 8,
    Karamel = 16
}

public static class Menu {
    public static int BoyFiyati(Boy b) {
        return b switch {
            Boy.Kucuk => 40,
            Boy.Orta => 55,
            Boy.Buyuk => 70,
            _ => throw new ArgumentOutOfRangeException(nameof(b), "Tanımsız boy")
        };
    }

    public static int EkstraFiyati(Ekstra e) {
        int ucret = 0;
        Ekstra[] onLiraliklar = { Ekstra.Sut, Ekstra.Seker, Ekstra.Krema, Ekstra.Buz };
        foreach (Ekstra kalem in onLiraliklar) {
            if (e.HasFlag(kalem))
                ucret += 10;
        }
        if (e.HasFlag(Ekstra.Karamel))
            ucret += 15;
        return ucret;
    }

    public static bool BoyOku(string metin, out Boy boy) {
        if (Enum.TryParse<Boy>(metin, ignoreCase: true, out boy) && Enum.IsDefined(boy))
            return true;
        boy = default;
        return false;
    }
}
