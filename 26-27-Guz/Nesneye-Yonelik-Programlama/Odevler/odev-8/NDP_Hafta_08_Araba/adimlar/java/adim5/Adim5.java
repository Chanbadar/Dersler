// NDP 8. Hafta · Adım 5: Kalıtım
// Çalıştırma: java adimlar/java/adim5/Adim5.java
package adim5;

public class Adim5 {
    public static void main(String[] args) {
        ElektrikliAraba e1 = new ElektrikliAraba("Togg", 80);
        e1.hizlan(30);      // Araba'dan miras
        e1.bilgiYaz();      // Araba'dan miras
        e1.sarjGoster();    // yalnızca ElektrikliAraba'da var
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
}

class ElektrikliAraba extends Araba {
    private int sarj;

    public ElektrikliAraba(String marka, int sarj) {
        super(marka);
        this.sarj = sarj;
    }

    public void sarjGoster() {
        System.out.println(marka + " şarj: %" + sarj);
    }
}
