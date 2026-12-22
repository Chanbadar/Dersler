// NDP 8. Hafta · Adım 4: Erişim belirteçleri ve sarmallama
// Çalıştırma: java adimlar/java/adim4/Adim4.java
package adim4;

public class Adim4 {
    public static void main(String[] args) {
        Araba a1 = new Araba("Toyota");
        a1.hizlan(50);
        a1.bilgiYaz();
        a1.hizlan(300);     // sınır: en fazla 200
        a1.bilgiYaz();
        a1.frenYap(500);    // sınır: en az 0
        a1.bilgiYaz();
        // a1.hiz = -40;    // HATA: hiz private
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
