// NDP 8. Hafta · Adım 5: Kalıtım
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim5.js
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

class ElektrikliAraba extends Araba {
    private sarj: number;

    constructor(marka: string, sarj: number) {
        super(marka);
        this.sarj = sarj;
    }

    sarjGoster(): void {
        console.log(`${this.marka} şarj: %${this.sarj}`);
    }
}

const e1 = new ElektrikliAraba("Togg", 80);
e1.hizlan(30);      // Araba'dan miras
e1.bilgiYaz();      // Araba'dan miras
e1.sarjGoster();    // yalnızca ElektrikliAraba'da var
