// NDP 8. Hafta · Adım 2: Alan, iki nesne ve referans
// Çalıştırma: java adimlar/java/adim2/Adim2.java
package adim2;

public class Adim2 {
    public static void main(String[] args) {
        Araba a1 = new Araba();
        a1.marka = "Toyota";
        Araba a2 = new Araba();
        a2.marka = "Fiat";
        a1.bilgiYaz();
        a2.bilgiYaz();

        Araba a3 = a1;                 // yeni araba değil: aynı arabanın ikinci adı
        a3.marka = "Toyota Corolla";
        a1.bilgiYaz();                 // a1 de değişti
    }
}

class Araba {
    public String marka = "";          // alan: her nesnenin kendi markası

    public void bilgiYaz() {
        System.out.println("Marka: " + marka);
    }
}
