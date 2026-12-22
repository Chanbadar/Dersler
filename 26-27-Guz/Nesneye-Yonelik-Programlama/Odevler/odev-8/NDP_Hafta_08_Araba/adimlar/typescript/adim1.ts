// NDP 8. Hafta · Adım 1: Sınıf, nesne ve metot
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim1.js
export {};   // her dosya ayrı modül: aynı sınıf adları çakışmasın

class Araba {
    kornaCal(): void {
        console.log("Bip bip!");
    }
}

const a = new Araba();   // nesne oluştur
a.kornaCal();            // nesnenin metodunu çağır
