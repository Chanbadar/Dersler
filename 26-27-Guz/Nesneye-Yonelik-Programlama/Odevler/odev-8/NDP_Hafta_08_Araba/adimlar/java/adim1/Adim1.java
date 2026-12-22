// NDP 8. Hafta · Adım 1: Sınıf, nesne ve metot
// Çalıştırma: java adimlar/java/adim1/Adim1.java
package adim1;

public class Adim1 {
    public static void main(String[] args) {
        Araba a = new Araba();   // nesne oluştur
        a.kornaCal();            // nesnenin metodunu çağır
    }
}

class Araba {
    public void kornaCal() {
        System.out.println("Bip bip!");
    }
}
