// NDP 8. Hafta · Adım 2: Alan, iki nesne ve referans
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim2.js
export {};   // her dosya ayrı modül: aynı sınıf adları çakışmasın

class Araba {
    marka: string = "";        // alan: her nesnenin kendi markası

    bilgiYaz(): void {
        console.log(`Marka: ${this.marka}`);
    }
}

const a1 = new Araba();
a1.marka = "Toyota";
const a2 = new Araba();
a2.marka = "Fiat";
a1.bilgiYaz();
a2.bilgiYaz();

const a3 = a1;                 // yeni araba değil: aynı arabanın ikinci adı
a3.marka = "Toyota Corolla";
a1.bilgiYaz();                 // a1 de değişti
