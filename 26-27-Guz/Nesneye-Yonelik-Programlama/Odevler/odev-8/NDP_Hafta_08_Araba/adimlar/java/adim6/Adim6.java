// NDP 8. Hafta · Adım 6: Ezme (override) ve çok biçimlilik
// Çalıştırma: java adimlar/java/adim6/Adim6.java
package adim6;

import java.util.List;

public class Adim6 {
    public static void main(String[] args) {
        List<Araba> garaj = List.of(
            new Araba("Toyota"),
            new ElektrikliAraba("Togg", 80)
        );
        for (Araba araba : garaj) {
            araba.kornaCal();   // her nesne kendi kornasını çalar
        }
    }
}

class Araba {
    protected String marka;     // bu sınıf, alt sınıflar ve aynı paket
    private int hiz;            // yalnızca bu sınıf

    public Araba(String marka) {
        this.marka = marka;
        this.hiz = 0;
    }

    public void hizlan(int miktar) {
        hiz = hiz + miktar;
        if (hiz > 200) hiz = 200;
    }

    public void frenYap(int miktar) {
        hiz = hiz - miktar;
        if (hiz < 0) hiz = 0;
    }

    public void bilgiYaz() {
        System.out.println(marka + " | hız: " + hiz + " km/s");
    }

    public void kornaCal() {                // Java'da virtual yazılmaz
        System.out.println(marka + ": Bip bip!");
    }
}

class ElektrikliAraba extends Araba {
    private int sarj;

    public ElektrikliAraba(String marka, int sarj) {
        super(marka);
        this.sarj = sarj;
    }

    @Override
    public void kornaCal() {                // yeniden yazıldı
        System.out.println(marka + ": Bip! (sessiz motor)");
    }
}
