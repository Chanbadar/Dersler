// NDP 8. Hafta · Adım 6: Ezme (override) ve çok biçimlilik
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim6.js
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

    kornaCal(): void {                  // TypeScript'te virtual yazılmaz
        console.log(`${this.marka}: Bip bip!`);
    }
}

class ElektrikliAraba extends Araba {
    private sarj: number;

    constructor(marka: string, sarj: number) {
        super(marka);
        this.sarj = sarj;
    }

    override kornaCal(): void {         // yeniden yazıldı
        console.log(`${this.marka}: Bip! (sessiz motor)`);
    }
}

const garaj: Araba[] = [new Araba("Toyota"), new ElektrikliAraba("Togg", 80)];
for (const araba of garaj) {
    araba.kornaCal();   // her nesne kendi kornasını çalar
}
