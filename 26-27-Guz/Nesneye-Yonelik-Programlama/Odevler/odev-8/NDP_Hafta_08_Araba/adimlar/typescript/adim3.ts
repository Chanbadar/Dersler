// NDP 8. Hafta · Adım 3: Yapıcı (constructor) ve varsayılan değer
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim3.js
export {};   // her dosya ayrı modül: aynı sınıf adları çakışmasın

class Araba {
    marka: string;

    constructor(marka: string = "Markasız") {   // yapıcı + varsayılan değer
        this.marka = marka;
    }

    bilgiYaz(): void {
        console.log(`Marka: ${this.marka}`);
    }
}

const a1 = new Araba("Toyota");
const a2 = new Araba();        // marka verilmedi: "Markasız"
a1.bilgiYaz();
a2.bilgiYaz();
