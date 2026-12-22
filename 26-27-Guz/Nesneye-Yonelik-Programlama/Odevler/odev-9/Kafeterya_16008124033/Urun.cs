public class StokYetersizException : Exception {
    public StokYetersizException() : base() { }
    public StokYetersizException(string mesaj) : base(mesaj) { }
    public StokYetersizException(string mesaj, Exception ic) : base(mesaj, ic) { }
}

public class Urun {
    public string Ad { get; }
    public int Stok { get; private set; }

    public Urun(string ad, int stok) {
        ArgumentException.ThrowIfNullOrWhiteSpace(ad);
        ArgumentOutOfRangeException.ThrowIfNegative(stok);
        Ad = ad;
        Stok = stok;
    }

    public void Sat(int adet) {
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(adet);
        if (Stok < adet)
            throw new StokYetersizException($"{Ad}: stok {Stok}, istenen {adet}");
        Stok -= adet;
    }
}
