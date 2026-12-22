// NDP 8. Hafta · Adım 3: Yapıcı (constructor) ve aşırı yükleme
// Çalıştırma: java adimlar/java/adim3/Adim3.java
package adim3;

public class Adim3 {
    public static void main(String[] args) {
        Araba a1 = new Araba("Toyota");
        Araba a2 = new Araba();        // parametresiz yapıcı
        a1.bilgiYaz();
        a2.bilgiYaz();
    }
}

class Araba {
    public String marka;

    public Araba(String marka) {       // yapıcı: nesne doğarken çalışır
        this.marka = marka;
    }

    public Araba() {                   // ikinci yapıcı (aşırı yükleme)
        this("Markasız");
    }

    public void bilgiYaz() {
        System.out.println("Marka: " + marka);
    }
}
