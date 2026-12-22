// Ödev 1 için hazır tipler. Bu dosyayı değiştirmeyin.
public struct BardakS {
    public int Ml;
}

public class BardakC {
    public int Ml;
}

public static class Islem {
    public static void Doldur(BardakS b) {
        b.Ml += 50;
    }
    public static void Doldur(BardakC b) {
        b.Ml += 50;
    }
    public static void DoldurRef(ref BardakS b) {
        b.Ml += 50;
    }
}
