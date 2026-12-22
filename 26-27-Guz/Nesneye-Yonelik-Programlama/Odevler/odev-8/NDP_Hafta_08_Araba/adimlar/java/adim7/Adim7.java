// NDP 8. Hafta · Adım 7: Soyut sınıf (abstract)
// Çalıştırma: java adimlar/java/adim7/Adim7.java
package adim7;

public class Adim7 {
    public static void main(String[] args) {
        Tasit t = new Araba("Opel");   // değişken soyut tipte olabilir
        t.hizlan(40);
        t.bilgiYaz();
        t.kornaCal();
        // Tasit x = new Tasit("X");   // HATA: soyut sınıftan nesne üretilemez
    }
}

abstract class Tasit {
    protected String marka;
    private int hiz;

    public Tasit(String marka) {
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

    public abstract void kornaCal();        // gövde yok: her taşıt kendisi yazar
}

class Araba extends Tasit {
    public Araba(String marka) {
        super(marka);
    }

    @Override
    public void kornaCal() {                // yazmak zorunlu
        System.out.println(marka + ": Bip bip!");
    }
}
