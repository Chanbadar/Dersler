// NDP 8. Hafta · Adım 8: Arayüz (interface)
// Derleme: npx tsc -p adimlar/typescript
// Çalıştırma: node adimlar/typescript/dist/adim8.js
export {};   // her dosya ayrı modül: aynı sınıf adları çakışmasın

interface SarjEdilebilir {              // sözleşme
    sarjEt(): void;
}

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
    override kornaCal(): void {
        console.log(`${this.marka}: Bip bip!`);
    }
}

class ElektrikliAraba extends Araba implements SarjEdilebilir {
    private sarj: number;

    constructor(marka: string, sarj: number) {
        super(marka);
        this.sarj = sarj;
    }

    override kornaCal(): void {
        console.log(`${this.marka}: Bip! (sessiz motor)`);
    }

    sarjEt(): void {
        this.sarj = 100;
        console.log(`${this.marka} şarj oldu: %${this.sarj}`);
    }
}

class Telefon implements SarjEdilebilir {   // taşıt değil ama şarj edilebilir
    private sarj: number = 20;

    sarjEt(): void {
        this.sarj = 100;
        console.log(`Telefon şarj oldu: %${this.sarj}`);
    }
}

const cihazlar: SarjEdilebilir[] = [new ElektrikliAraba("Togg", 80), new Telefon()];
for (const cihaz of cihazlar) {
    cihaz.sarjEt();
}
