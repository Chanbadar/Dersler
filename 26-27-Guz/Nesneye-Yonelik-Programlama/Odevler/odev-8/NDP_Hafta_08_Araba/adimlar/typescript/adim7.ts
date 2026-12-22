// NDP 8. Hafta · Adım 7: Soyut sınıf (abstract)
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim7.js
export {};   // her dosya ayrı modül: aynı sınıf adları çakışmasın

abstract class Tasit {
    protected marka: string;
    #hiz: number = 0;

    constructor(marka: string) {
        this.marka = marka;
    }

    hizlan(miktar: number): void {
        this.#hiz = this.#hiz + miktar;
        if (this.#hiz > 200) this.#hiz = 200;
    }

    frenYap(miktar: number): void {
        this.#hiz = this.#hiz - miktar;
        if (this.#hiz < 0) this.#hiz = 0;
    }

    bilgiYaz(): void {
        console.log(`${this.marka} | hız: ${this.#hiz} km/s`);
    }

    abstract kornaCal(): void;          // gövde yok: her taşıt kendisi yazar
}

class Araba extends Tasit {
    override kornaCal(): void {         // yazmak zorunlu
        console.log(`${this.marka}: Bip bip!`);
    }
}

const t: Tasit = new Araba("Opel");     // değişken soyut tipte olabilir
t.hizlan(40);
t.bilgiYaz();
t.kornaCal();
// const x = new Tasit("X");            // HATA: soyut sınıftan nesne üretilemez
