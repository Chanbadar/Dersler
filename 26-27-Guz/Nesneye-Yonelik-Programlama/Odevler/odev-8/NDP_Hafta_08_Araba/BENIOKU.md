# NDP 8. Hafta — Bir Araba, Beş Dil

Bu pakette **aynı Araba örneği** beş dilde yazılmıştır: C#, Java, Python, Ruby ve TypeScript.
Beş dildeki programlar **satırı satırına aynı çıktıyı** verir. Böylece yalnızca yazım biçiminin nasıl değiştiğine odaklanabilirsiniz.

## Klasörler

```
NDP_Hafta_08_Araba/
├── UYGULAMA_FOYU.md        ← buradan başlayın: adım adım uygulama
├── adimlar/                ← 8 küçük adım, her biri 5 dilde
│   ├── csharp/adim1 … adim8
│   ├── java/adim1 … adim8
│   ├── python/adim1.py … adim8.py
│   ├── ruby/adim1.rb … adim8.rb
│   ├── typescript/adim1.ts … adim8.ts
│   └── CIKTILAR.md         ← her adımın beklenen çıktısı
├── csharp/  java/  python/  ruby/  typescript/
│                           ← TAM PROGRAM: 8 adımın hepsi bir arada
├── BEKLENEN_CIKTI.txt      ← tam programın çıktısı (27 satır)
├── GOREVLER.md             ← 6 görevin kısa listesi
└── cozumler/               ← görev çözümleri (5 dilde) ve beklenen çıktı
```

## Sekiz adım

| Adım | Konu | Ne öğreniyoruz? |
|---|---|---|
| 1 | Sınıf, nesne, metot | `class`, `new`, metot çağırma |
| 2 | Alan ve referans | Her nesnenin kendi verisi; `a3 = a1` aynı nesneyi gösterir |
| 3 | Yapıcı | Nesne doğarken çalışan metot; aşırı yükleme / varsayılan değer |
| 4 | Erişim belirteçleri ve sarmallama | `public`, `private`, `protected`; hız 0–200 arasında |
| 5 | Kalıtım | `ElektrikliAraba : Araba`, `base(marka)` |
| 6 | virtual / override | Aynı çağrı, farklı korna (çok biçimlilik) |
| 7 | Soyut sınıf | `abstract class Tasit`, `abstract void KornaCal()` |
| 8 | Arayüz | `interface ISarjEdilebilir`; Telefon da şarj olur |

## Çalıştırma

VS Code'da **File > Open Folder** ile `NDP_Hafta_08_Araba` klasörünü açın, **Terminal > New Terminal** ile terminali açın. Bütün komutlar paket kökünde çalıştırılır.

**Adım adım örnekler** (N yerine 1–8):

| Dil | Komut |
|---|---|
| C# | `dotnet run --project adimlar/csharp/adimN` |
| Java | `java adimlar/java/adimN/AdimN.java` |
| Python | `py -3 adimlar/python/adimN.py` (macOS/Linux: `python3`) |
| Ruby | `ruby adimlar/ruby/adimN.rb` |
| TypeScript | bir kez `npm install`; sonra `npx tsc -p adimlar/typescript` ve `node adimlar/typescript/dist/adimN.js` |

**Tam program:**

| Dil | Komut | Gerekli kurulum |
|---|---|---|
| C# | `dotnet run --project csharp` | .NET 10 SDK |
| Java | `java java/ArabaUygulamasi.java` | JDK 21 |
| Python | `py -3 python/araba.py` | Python 3.10+ |
| Ruby | `ruby ruby/araba.rb` | Ruby 3.x |
| TypeScript | `npx tsc -p typescript`, sonra `node typescript/dist/araba.js` | Node.js + npm |

Çözümler için yol başına `cozumler/` ekleyin (ör. `dotnet run --project cozumler/csharp`, `java cozumler/java/ArabaCozum.java`, `py -3 cozumler/python/araba_cozum.py`).

## Sık karşılaşılan sorunlar

- **Türkçe karakterler `?` görünüyor:** Terminalde önce `chcp 65001` yazın. Java'da sorun sürerse: `java -Dstdout.encoding=UTF-8 java/ArabaUygulamasi.java`
- **PowerShell `npm`/`npx` komutlarını engelliyor:** `npm.cmd install` ve `npx.cmd tsc ...` biçiminde yazın.
- **VS Code Java eklentisi “duplicate class” uyarısı veriyor:** Tam program ve çözüm dosyasında aynı sınıf adları bulunduğu için editör uyarı gösterebilir. Komut satırından çalıştırma etkilenmez.
- **C# mesajları Türkçe/İngilizce:** Derleyici mesajlarının dili .NET kurulumunuza bağlıdır; hata kodu (ör. CS0122) her iki durumda da aynıdır.
