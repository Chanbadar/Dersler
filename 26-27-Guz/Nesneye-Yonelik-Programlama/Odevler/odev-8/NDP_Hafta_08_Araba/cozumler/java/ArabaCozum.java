// =============================================================
//  NDP 8. Hafta - Araba örneği: GÖREV ÇÖZÜMLERİ (Java)
//  Çalıştırma (paket kökünde):  java cozumler/java/ArabaCozum.java
//  8 adımın hepsi bu dosyada bir arada. Adım adım hâli: adimlar/
// =============================================================
import java.util.ArrayList;
import java.util.List;

public class ArabaCozum {
    public static void main(String[] args) {
        System.out.println("=== 1) Sınıf ve nesne ===");
        Araba a1 = new Araba("Toyota");
        Araba a2 = new Araba("Fiat");
        a1.bilgiYaz();
        a2.bilgiYaz();

        System.out.println("=== 2) Yapıcı ===");
        Araba a0 = new Araba();         // parametresiz yapıcı: "Markasız"
        a0.bilgiYaz();

        System.out.println("=== 3) Metot ve referans ===");
        a1.hizlan(50);                  // yalnızca a1 değişir
        a1.bilgiYaz();
        a2.bilgiYaz();
        Araba a3 = a1;                  // a3 ile a1 aynı arabayı gösterir
        a3.hizlan(20);
        a1.bilgiYaz();                  // 70: a1 de etkilendi

        System.out.println("=== 4) Sarmallama ===");
        a1.hizlan(300);                 // sınır: en fazla 200
        a1.bilgiYaz();
        a1.frenYap(500);                // sınır: en az 0
        a1.bilgiYaz();
        // a1.hiz = -40;                // HATA: hiz private

        System.out.println("=== 5) Kalıtım ===");
        ElektrikliAraba e1 = new ElektrikliAraba("Togg", 80);
        e1.hizlan(30);                  // Tasit'ten miras
        e1.bilgiYaz();                  // Tasit'ten miras
        e1.sarjGoster();                // yalnızca ElektrikliAraba'da var

        System.out.println("=== 6) Çok biçimlilik ===");
        List<Tasit> garaj = new ArrayList<>(List.of(a1, a2, e1));
        for (Tasit arac : garaj) {
            arac.kornaCal();            // her nesne kendi kornasını çalar
        }

        System.out.println("=== 7) Soyut sınıf ===");
        Tasit t = new Araba("Opel");    // değişken soyut tipte olabilir
        t.hizlan(40);
        t.bilgiYaz();
        t.kornaCal();
        // Tasit x = new Tasit("X");    // HATA: soyut sınıftan nesne üretilemez

        System.out.println("=== 8) Arayüz ===");
        List<SarjEdilebilir> cihazlar = new ArrayList<>(List.of(e1, new Telefon()));
        for (SarjEdilebilir cihaz : cihazlar) {
            cihaz.sarjEt();
        }

        // ===================== GÖREVLER =====================
        System.out.println("=== Görev 1-2 ===");
        Araba r = new Araba("Renault");
        r.hizlan(120);
        r.frenYap(40);
        r.bilgiYaz();
        r.hizlan(-50);                  // negatif: yok sayılmalı
        r.bilgiYaz();

        System.out.println("=== Görev 3-4 ===");
        Kamyon k = new Kamyon("Ford", 12);
        k.yukYaz();
        garaj.add(k);
        for (Tasit arac : garaj) {
            arac.kornaCal();
        }

        System.out.println("=== Görev 5 ===");
        cihazlar.add(new Laptop());
        for (SarjEdilebilir cihaz : cihazlar) {
            cihaz.sarjEt();
        }
    }
}

// -------------------------------------------------------------
//  SINIFLAR
// -------------------------------------------------------------

interface SarjEdilebilir {                  // sözleşme
    void sarjEt();
}

abstract class Tasit {                      // soyut: doğrudan nesnesi üretilemez
    protected String marka;
    private int hiz;

    public Tasit(String marka) {
        this.marka = marka;
        this.hiz = 0;
    }

    public void hizlan(int miktar) {
        if (miktar < 0) return;             // GÖREV 2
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

    public Araba() {                        // aşırı yükleme: ikinci yapıcı
        this("Markasız");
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

    public void sarjGoster() {
        System.out.println(marka + " şarj: %" + sarj);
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

// GÖREV 3: Tasit'ten türeyen Kamyon
class Kamyon extends Tasit {
    private int yuk;

    public Kamyon(String marka, int yuk) {
        super(marka);
        this.yuk = yuk;
    }

    public void yukYaz() {
        System.out.println(marka + " yük: " + yuk + " ton");
    }

    @Override
    public void kornaCal() {                // abstract: yazmak zorunlu
        System.out.println(marka + ": Düüüt!");
    }
}

// GÖREV 5: taşıt değil ama şarj edilebilir
class Laptop implements SarjEdilebilir {
    @Override
    public void sarjEt() {
        System.out.println("Laptop şarj oldu: %100");
    }
}
