// =============================================================
//  NDP 8. Hafta - Araba örneği: GÖREV ÇÖZÜMLERİ (TypeScript)
//  Derleme  (paket kökünde):  npx tsc -p cozumler/typescript
//  Çalıştırma:                node cozumler/typescript/dist/araba_cozum.js
//  8 adımın hepsi bu dosyada bir arada. Adım adım hâli: adimlar/
// =============================================================

interface SarjEdilebilir {                  // sözleşme
    sarjEt(): void;
}

abstract class Tasit {                      // soyut: doğrudan nesnesi üretilemez
    protected marka: string;                // bu sınıf ve alt sınıflar
    #hiz: number = 0;                       // # : gerçekten gizli (çalışırken de)

    constructor(marka: string) {
        this.marka = marka;
    }

    hizlan(miktar: number): void {
        if (miktar < 0) return;             // GÖREV 2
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

    abstract kornaCal(): void;              // gövde yok: her taşıt kendisi yazar
}

class Araba extends Tasit {
    constructor(marka: string = "Markasız") {   // varsayılan değer
        super(marka);
    }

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

    sarjGoster(): void {
        console.log(`${this.marka} şarj: %${this.sarj}`);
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

// GÖREV 3: Tasit'ten türeyen Kamyon
class Kamyon extends Tasit {
    private yuk: number;

    constructor(marka: string, yuk: number) {
        super(marka);
        this.yuk = yuk;
    }

    yukYaz(): void {
        console.log(`${this.marka} yük: ${this.yuk} ton`);
    }

    override kornaCal(): void {             // abstract: yazmak zorunlu
        console.log(`${this.marka}: Düüüt!`);
    }
}

// GÖREV 5: taşıt değil ama şarj edilebilir
class Laptop implements SarjEdilebilir {
    sarjEt(): void {
        console.log("Laptop şarj oldu: %100");
    }
}

// -------------------------------------------------------------
//  PROGRAM
// -------------------------------------------------------------
console.log("=== 1) Sınıf ve nesne ===");
const a1 = new Araba("Toyota");
const a2 = new Araba("Fiat");
a1.bilgiYaz();
a2.bilgiYaz();

console.log("=== 2) Yapıcı ===");
const a0 = new Araba();                 // marka verilmedi: "Markasız"
a0.bilgiYaz();

console.log("=== 3) Metot ve referans ===");
a1.hizlan(50);                          // yalnızca a1 değişir
a1.bilgiYaz();
a2.bilgiYaz();
const a3 = a1;                          // a3 ile a1 aynı arabayı gösterir
a3.hizlan(20);
a1.bilgiYaz();                          // 70: a1 de etkilendi

console.log("=== 4) Sarmallama ===");
a1.hizlan(300);                         // sınır: en fazla 200
a1.bilgiYaz();
a1.frenYap(500);                        // sınır: en az 0
a1.bilgiYaz();
// a1.#hiz = -40;                       // HATA: #hiz sınıf dışından görünmez

console.log("=== 5) Kalıtım ===");
const e1 = new ElektrikliAraba("Togg", 80);
e1.hizlan(30);                          // Tasit'ten miras
e1.bilgiYaz();                          // Tasit'ten miras
e1.sarjGoster();                        // yalnızca ElektrikliAraba'da var

console.log("=== 6) Çok biçimlilik ===");
const garaj: Tasit[] = [a1, a2, e1];
for (const arac of garaj) {
    arac.kornaCal();                    // her nesne kendi kornasını çalar
}

console.log("=== 7) Soyut sınıf ===");
const t: Tasit = new Araba("Opel");     // değişken soyut tipte olabilir
t.hizlan(40);
t.bilgiYaz();
t.kornaCal();
// const x = new Tasit("X");            // HATA: soyut sınıftan nesne üretilemez

console.log("=== 8) Arayüz ===");
const cihazlar: SarjEdilebilir[] = [e1, new Telefon()];
for (const cihaz of cihazlar) {
    cihaz.sarjEt();
}

// ===================== GÖREVLER =====================
console.log("=== Görev 1-2 ===");
const r = new Araba("Renault");
r.hizlan(120);
r.frenYap(40);
r.bilgiYaz();
r.hizlan(-50);                          // negatif: yok sayılmalı
r.bilgiYaz();

console.log("=== Görev 3-4 ===");
const k = new Kamyon("Ford", 12);
k.yukYaz();
garaj.push(k);
for (const arac of garaj) {
    arac.kornaCal();
}

console.log("=== Görev 5 ===");
cihazlar.push(new Laptop());
for (const cihaz of cihazlar) {
    cihaz.sarjEt();
}
