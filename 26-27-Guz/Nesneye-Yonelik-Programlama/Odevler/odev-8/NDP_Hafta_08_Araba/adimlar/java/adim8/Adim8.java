// NDP 8. Hafta · Adım 8: Arayüz (interface)
// Çalıştırma: java adimlar/java/adim8/Adim8.java
package adim8;

import java.util.List;

public class Adim8 {
    public static void main(String[] args) {
        List<SarjEdilebilir> cihazlar = List.of(
            new ElektrikliAraba("Togg", 80),
            new Telefon()
        );
        for (SarjEdilebilir cihaz : cihazlar) {
            cihaz.sarjEt();
        }
    }
}

interface SarjEdilebilir {                  // sözleşme
    void sarjEt();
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
    public void kornaCal() {
        System.out.println(marka + ": Bip bip!");
    }
}

class ElektrikliAraba extends Araba implements SarjEdilebilir {
    private int sarj;

    public ElektrikliAraba(String marka, int sarj) {
        super(marka);
        this.sarj = sarj;
    }

    @Override
    public void kornaCal() {
        System.out.println(marka + ": Bip! (sessiz motor)");
    }

    @Override
    public void sarjEt() {
        sarj = 100;
        System.out.println(marka + " şarj oldu: %" + sarj);
    }
}

class Telefon implements SarjEdilebilir {   // taşıt değil ama şarj edilebilir
    private int sarj = 20;

    @Override
    public void sarjEt() {
        sarj = 100;
        System.out.println("Telefon şarj oldu: %" + sarj);
    }
}
