// NDP 8. Hafta · Adım 4: Erişim belirteçleri ve sarmallama
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim4.js
export {};   // her dosya ayrı modül: aynı sınıf adları çakışmasın

class Araba {
    protected marka: string;    // bu sınıf ve alt sınıflar
    #hiz: number = 0;           // # : gerçekten gizli (çalışırken de)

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
}

const a1 = new Araba("Toyota");
a1.hizlan(50);
a1.bilgiYaz();
a1.hizlan(300);     // sınır: en fazla 200
a1.bilgiYaz();
a1.frenYap(500);    // sınır: en az 0
a1.bilgiYaz();
// a1.#hiz = -40;   // HATA: #hiz sınıf dışından görünmez
