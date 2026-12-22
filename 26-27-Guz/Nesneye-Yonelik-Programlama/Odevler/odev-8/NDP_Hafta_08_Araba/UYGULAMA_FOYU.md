# NDP 8. Hafta — Uygulama Föyü

## Bir Araba, Beş Dil: OOP'yi sekiz adımda kuralım

| | |
|---|---|
| **Amaç** | Nesneye dayalı programlamanın temel kavramlarını (sınıf, nesne, yapıcı, erişim belirteçleri, sarmallama, kalıtım, virtual/override, soyut sınıf, arayüz) tek bir Araba örneği üzerinde adım adım kurmak ve aynı programın beş dilde nasıl yazıldığını görmek. |
| **Çalışma biçimi** | Önce C# ile sekiz adımı izleyin, sonra seçtiğiniz ikinci bir dilde aynı adımlara bakın, en son görevleri çözün. |
| **Gerekenler** | VS Code, .NET 10 SDK. İkinci dil için JDK 21, Python 3.10+, Ruby 3.x veya Node.js (biri yeterli). |

> **İpucu:** Bu dosyayı VS Code'da açıp **Ctrl+Shift+V** tuşlarına basarsanız biçimlendirilmiş hâlini görürsünüz.

---

## 0. Hazırlık

1. ZIP dosyasını **Tümünü ayıkla** ile çıkarın.
2. VS Code'da **File > Open Folder** ile `NDP_Hafta_08_Araba` klasörünü açın.
3. **Terminal > New Terminal** ile terminali açın. Türkçe karakterler bozuk çıkarsa önce `chcp 65001` yazın.
4. İlk adımı çalıştırın:
   ```
   dotnet run --project adimlar/csharp/adim1
   ```
   Ekranda `Bip bip!` görüyorsanız hazırsınız.

Her adımda şu düzeni izleyin: **Dosyayı aç → Kodu oku → Çalıştır → Çıktıyı kontrol et → “Dene” kısmını yap → Ctrl+Z ile geri al.**
“Dene” kısımlarında bilerek hata yapıyoruz. Derleyicinin verdiği hata, kavramın kanıtıdır. Hata mesajları .NET dil ayarınıza göre Türkçe görünebilir; hata kodu (CS0122 gibi) aynıdır.

---

## 1. Sekiz adım (C#)

### Adım 1 — Sınıf, nesne ve metot

**Dosya:** `adimlar/csharp/adim1/Program.cs`

```csharp
Araba a = new Araba();   // nesne oluştur
a.KornaCal();            // nesnenin metodunu çağır

class Araba
{
    public void KornaCal()
    {
        Console.WriteLine("Bip bip!");
    }
}
```

**Beklenen çıktı:** `Bip bip!`

> C#'ta dosyanın üstündeki komutlar (üst düzey komutlar) sınıf tanımlarından **önce** gelmelidir. Sınıfı üste yazarsanız `CS8803` hatası alırsınız.

**Neden böyle?** `class Araba` bir kalıptır (çizim). `new Araba()` bu kalıptan gerçek bir araba üretir. Nokta işareti (`a.KornaCal()`) “a isimli arabaya korna çal de” anlamına gelir.

**Dene:** `a.KornaCal();` satırını bir kez daha yazın. Çıktı iki satır olur: aynı nesneye iki kez aynı işi yaptırdınız.

### Adım 2 — Alan, iki nesne ve referans

**Dosya:** `adimlar/csharp/adim2/Program.cs`

```csharp
Araba a1 = new Araba();
a1.marka = "Toyota";
Araba a2 = new Araba();
a2.marka = "Fiat";
a1.BilgiYaz();
a2.BilgiYaz();

Araba a3 = a1;                 // yeni araba değil: aynı arabanın ikinci adı
a3.marka = "Toyota Corolla";
a1.BilgiYaz();                 // a1 de değişti
```

**Beklenen çıktı:**
```
Marka: Toyota
Marka: Fiat
Marka: Toyota Corolla
```

**Neden böyle?** `marka` bir **alandır**: her nesne kendi markasını taşır. `a3 = a1` yeni bir araba üretmez; `a1` ve `a3` aynı arabayı gösteren iki **referanstır** (iki isim, tek araba). Bu yüzden `a3` üzerinden yapılan değişiklik `a1`'de de görünür.

**Dene:** `Araba a3 = a1;` satırını `Araba a3 = new Araba();` yapın. Son satır yine `Marka: Toyota` olur: artık iki ayrı araba vardır.

### Adım 3 — Yapıcı ve aşırı yükleme

**Dosya:** `adimlar/csharp/adim3/Program.cs`

```csharp
public Araba(string marka)          // yapıcı: nesne doğarken çalışır
{
    this.marka = marka;
}

public Araba() : this("Markasız")   // ikinci yapıcı (aşırı yükleme)
{
}
```

**Beklenen çıktı:**
```
Marka: Toyota
Marka: Markasız
```

**Neden böyle?** Yapıcı (constructor), nesne `new` ile oluşurken **bir kez** çalışır ve başlangıç değerlerini verir. Aynı adla, farklı parametrelerle iki yapıcı yazmaya **aşırı yükleme (overload)** denir. `: this("Markasız")` öteki yapıcıyı çağırır. `this.marka` nesnenin alanı, `marka` ise parametredir.

**Dene:** Parametresiz yapıcıyı (`public Araba() : this("Markasız") { }`) silin. Derleyici `new Araba()` satırını kabul etmez:
```
error CS7036: There is no argument given that corresponds to the required parameter 'marka' of 'Araba.Araba(string)'
```

### Adım 4 — Erişim belirteçleri ve sarmallama

**Dosya:** `adimlar/csharp/adim4/Program.cs`

| Belirteç | Kim erişebilir? | Araba'da |
|---|---|---|
| `public` | Herkes | `Hizlan()`, `FrenYap()`, `BilgiYaz()` |
| `protected` | Sınıfın kendisi ve alt sınıfları | `marka` |
| `private` | Yalnızca sınıfın kendisi | `hiz` |

```csharp
private int hiz;

public void Hizlan(int miktar)
{
    hiz = hiz + miktar;
    if (hiz > 200) hiz = 200;
}
```

**Beklenen çıktı:**
```
Toyota | hız: 50 km/s
Toyota | hız: 200 km/s
Toyota | hız: 0 km/s
```

**Neden böyle?** **Sarmallama** = veriyi gizle (`private`), değiştirmek için kurallı bir kapı aç (`public` metot). 300 hızlanma istendi ama kural 200'de kesti; 500 fren yapıldı ama hız 0'ın altına inmedi. **Soyutlama** da burada başlar: ana program yalnızca `Hizlan` der; hızın nasıl hesaplandığını bilmez.

**Dene:** `// a1.hiz = -40;` satırının başındaki `//` işaretini silin:
```
error CS0122: 'Araba.hiz' is inaccessible due to its protection level
```

### Adım 5 — Kalıtım

**Dosya:** `adimlar/csharp/adim5/Program.cs`

```csharp
class ElektrikliAraba : Araba
{
    private int sarj;

    public ElektrikliAraba(string marka, int sarj) : base(marka)
    {
        this.sarj = sarj;
    }

    public void SarjGoster()
    {
        Console.WriteLine($"{marka} şarj: %{sarj}");
    }
}
```

**Beklenen çıktı:**
```
Togg | hız: 30 km/s
Togg şarj: %80
```

**Neden böyle?** “Elektrikli araba **bir** arabadır.” `: Araba` ile Araba'nın alanlarını ve metotlarını devralır; `Hizlan` ve `BilgiYaz` hiç yazılmadığı hâlde çalışır. `: base(marka)` markayı üst sınıfın yapıcısına gönderir. `marka` alanı `protected` olduğu için alt sınıf onu kullanabilir.

**Dene:** Ana programın sonuna ekleyin:
```csharp
Araba x = e1;
x.SarjGoster();
```
```
error CS1061: 'Araba' does not contain a definition for 'SarjGoster' ...
```
Değişkenin tipi `Araba` olduğu için derleyici yalnızca Araba'nın metotlarını görür.

### Adım 6 — virtual, override ve çok biçimlilik

**Dosya:** `adimlar/csharp/adim6/Program.cs`

```csharp
// Araba içinde
public virtual void KornaCal()          // alt sınıf değiştirebilir
{
    Console.WriteLine($"{marka}: Bip bip!");
}

// ElektrikliAraba içinde
public override void KornaCal()         // yeniden yazıldı
{
    Console.WriteLine($"{marka}: Bip! (sessiz motor)");
}
```

**Beklenen çıktı:**
```
Toyota: Bip bip!
Togg: Bip! (sessiz motor)
```

**Neden böyle?** `virtual` bir **izindir**: “alt sınıflar bu metodu değiştirebilir.” `override` o izni kullanarak metodu yeniden yazar. `List<Araba>` içindeki her nesneye aynı `KornaCal()` çağrısı yapılır; program çalışırken her nesne **kendi** metodunu çalıştırır. Buna **çok biçimlilik** denir.

**Dene:** `Araba` sınıfındaki `virtual` kelimesini silin:
```
error CS0506: 'ElektrikliAraba.KornaCal()': cannot override inherited member 'Araba.KornaCal()' because it is not marked virtual, abstract, or override
```

> **Overload ile override karıştırılmasın:** Overload (Adım 3) aynı adı farklı parametrelerle yazmaktır; hangisinin çalışacağı derlerken seçilir. Override (Adım 6) alt sınıfın üst sınıftaki metodu yeniden yazmasıdır; hangisinin çalışacağı program çalışırken nesneye bakılarak seçilir.

### Adım 7 — Soyut sınıf (abstract)

**Dosya:** `adimlar/csharp/adim7/Program.cs`

```csharp
abstract class Tasit
{
    // marka, hiz, Hizlan(), FrenYap(), BilgiYaz() burada (ortak kod)

    public abstract void KornaCal();    // gövde yok: her taşıt kendisi yazar
}

class Araba : Tasit
{
    public Araba(string marka) : base(marka)
    {
    }

    public override void KornaCal()     // yazmak zorunlu
    {
        Console.WriteLine($"{marka}: Bip bip!");
    }
}
```

**Beklenen çıktı:**
```
Opel | hız: 40 km/s
Opel: Bip bip!
```

**Neden böyle?** Yolda “genel bir taşıt” göremezsiniz; gördüğünüz şey ya araba ya kamyondur. `Tasit` ortak kodu (hız, fren) taşır ama korna sesini bilmez. `abstract` sınıftan **nesne üretilemez**; `abstract` metodu alt sınıf **yazmak zorundadır**.

**Dene 1:** `// Tasit x = new Tasit("X");` satırının yorumunu kaldırın:
```
error CS0144: Cannot create an instance of the abstract type or interface 'Tasit'
```
**Dene 2:** `Araba` sınıfındaki `KornaCal` metodunu silin:
```
error CS0534: 'Araba' does not implement inherited abstract member 'Tasit.KornaCal()'
```

### Adım 8 — Arayüz (interface)

**Dosya:** `adimlar/csharp/adim8/Program.cs`

```csharp
interface ISarjEdilebilir                   // sözleşme
{
    void SarjEt();
}

class ElektrikliAraba : Araba, ISarjEdilebilir { ... }

class Telefon : ISarjEdilebilir             // taşıt değil ama şarj edilebilir
{
    private int sarj = 20;

    public void SarjEt()
    {
        sarj = 100;
        Console.WriteLine($"Telefon şarj oldu: %{sarj}");
    }
}
```

**Beklenen çıktı:**
```
Togg şarj oldu: %100
Telefon şarj oldu: %100
```

**Neden böyle?** Arayüz kod vermez, **söz alır**: “Beni uygulayan her sınıf `SarjEt()` yazacak.” Telefon bir taşıt değildir; Togg ile ortak tek yeteneği şarj olabilmesidir. Bir sınıfın tek üst sınıfı olur ama birden çok arayüzü olabilir.

**Dene:** `Telefon` sınıfındaki `SarjEt` metodunu silin:
```
error CS0535: 'Telefon' does not implement interface member 'ISarjEdilebilir.SarjEt()'
```

> **Hangisini seçmeli?** “X **bir** Y’dir” → kalıtım. “Ortak kod var ama bir kısmını alt sınıf doldurmalı” → soyut sınıf. “X … **yapabilir**” → arayüz.

---

## 2. Tam program

Sekiz adımın hepsi `csharp/Program.cs` dosyasında bir aradadır:

```
dotnet run --project csharp
```

Çıktı 27 satırdır ve `BEKLENEN_CIKTI.txt` ile aynı olmalıdır. Her `=== N) ... ===` başlığı bir adımı gösterir.

---

## 3. Aynı program diğer dillerde

Bir dil seçin ve aynı adımları o dilde çalıştırın (komutlar `adimlar/CIKTILAR.md` dosyasında). Çıktılar C# ile **aynı** olmalıdır. Sonra tabloyu doldurun:

| C#'ta | Java | Python | Ruby | TypeScript |
|---|---|---|---|---|
| `class Araba` | | | | |
| `new Araba("Toyota")` | | | | |
| `public Araba(string marka)` | | | | |
| `private int hiz;` | | | | |
| `class ElektrikliAraba : Araba` | | | | |
| `: base(marka)` | | | | |
| `virtual` / `override` | | | | |
| `abstract class Tasit` | | | | |
| `interface ISarjEdilebilir` | | | | |
| `Console.WriteLine` | | | | |

### Üç deney: diller nasıl tepki veriyor?

**Deney A — Gizlilik** (Adım 4'teki yorum satırını açın):

| Dil | Satır | Ne olur? |
|---|---|---|
| C# | `a1.hiz = -40;` | Derleme hatası CS0122 |
| Java | `a1.hiz = -40;` | Derleme hatası: *hiz has private access in Araba* |
| TypeScript | `a1.#hiz = -40;` | `tsc` hatası TS18013; `#` çalışırken de korur |
| Ruby | `a1.hiz = -40` | Çalışırken `NoMethodError` |
| Python | `a1._hiz = -40` | **Hata yok!** Hız -40 olur. `_` yalnızca bir uyarıdır |

**Deney B — Tip denetimi** (`Hizlan("elli")`, Python/Ruby'de `hizlan("elli")`):

| Dil | Hata ne zaman çıkar? |
|---|---|
| C#, Java, TypeScript | Program çalışmadan önce (derleyici reddeder) |
| Python, Ruby | Program başlar, o satıra gelince `TypeError` |

**Deney C — Soyut sınıftan nesne** (Adım 7'deki yorum satırını açın):

| Dil | Ne olur? |
|---|---|
| C# | CS0144 |
| Java | *Tasit is abstract; cannot be instantiated* |
| TypeScript | TS2511: *Cannot create an instance of an abstract class* |
| Python | `TypeError: Can't instantiate abstract class Tasit ...` |
| Ruby | Nesne oluşur; `korna_cal` çağrılınca `NotImplementedError` |

> **Neden Python ve Ruby'de derleyici yok?** Ayrı bir derleme komutu yoktur ama çeviri yine yapılır: Yorumlayıcı dosyayı okur, yazım hatası varsa başlamaz, kodu arka planda bayt koduna çevirir ve hemen çalıştırır. Türleri önceden yazmadığımız için tür hataları ancak o satıra gelindiğinde ortaya çıkar.

---

## 4. Görevler

Görevleri **tam programda** (`csharp/Program.cs`) yapın. Görev kodunu `=== 8) Arayüz ===` bölümünün altına, sınıf tanımlarının üstüne yazın. Çözümler `cozumler/` klasöründedir; önce kendiniz deneyin.

### Görev 1 — Yeni bir nesne
`Renault` markalı bir araba oluşturun; 120 hızlandırın, 40 fren yapın, bilgisini yazdırın.
```csharp
Console.WriteLine("=== Görev 1-2 ===");
Araba r = new Araba("Renault");
r.Hizlan(120);
r.FrenYap(40);
r.BilgiYaz();
```
**Beklenen:** `Renault | hız: 80 km/s`

### Görev 2 — Sarmallama: negatif hızı engelle
`Tasit` sınıfındaki `Hizlan` metodunun ilk satırına ekleyin:
```csharp
if (miktar < 0) return;
```
Sonra ana programda `r.Hizlan(-50);` ve `r.BilgiYaz();` yazın. **Beklenen:** yine `Renault | hız: 80 km/s`. Kural `Tasit`'in içinde olduğu için bütün taşıtlar bu kurala kendiliğinden uyar.

### Görev 3 — Kalıtım ve soyut sınıf: Kamyon
`Tasit`'ten türeyen bir `Kamyon` sınıfı yazın:
1. `class Kamyon : Tasit`
2. Alan: `private int yuk;`
3. Yapıcı: `public Kamyon(string marka, int yuk) : base(marka)`
4. Metot: `YukYaz()` → `Ford yük: 12 ton`
5. `public override void KornaCal()` → `Ford: Düüüt!` (Tasit'te abstract olduğu için yazmak **zorunlu**)

Ana programda: `Kamyon k = new Kamyon("Ford", 12);` ve `k.YukYaz();` **Beklenen:** `Ford yük: 12 ton`

### Görev 4 — Çok biçimlilik
`garaj.Add(k);` yazın ve 6. bölümdeki `foreach` döngüsünün aynısını alta kopyalayın. **Beklenen:**
```
Toyota: Bip bip!
Fiat: Bip bip!
Togg: Bip! (sessiz motor)
Ford: Düüüt!
```
**Soru:** Döngüye dokunmadığımız hâlde kamyon neden “Düüüt!” dedi?

### Görev 5 — Arayüz: Laptop
Taşıt olmayan ama şarj edilebilen bir `Laptop` sınıfı yazın:
```csharp
class Laptop : ISarjEdilebilir
{
    public void SarjEt()
    {
        Console.WriteLine("Laptop şarj oldu: %100");
    }
}
```
`cihazlar.Add(new Laptop());` yazın ve 8. bölümdeki döngüyü alta kopyalayın. **Beklenen son satır:** `Laptop şarj oldu: %100`
**Soru:** Laptop'ı neden `Tasit`'ten türetmedik?

### Görev 6 — İkinci dil
Görev 3 ve 5'i seçtiğiniz ikinci dilde yazın.

| Dil | Kamyon | Laptop | Listeye ekleme |
|---|---|---|---|
| Java | `class Kamyon extends Tasit` + `super(marka);` + `@Override` | `class Laptop implements SarjEdilebilir` | `garaj.add(k)` |
| Python | `class Kamyon(Tasit):` + `super().__init__(marka)` | `class Laptop(SarjEdilebilir):` | `garaj.append(k)` |
| Ruby | `class Kamyon < Tasit` + `super(marka)` | `class Laptop` (arayüz yok, `sarj_et` yeter) | `garaj << k` |
| TypeScript | `class Kamyon extends Tasit` + `super(marka);` + `override` | `class Laptop implements SarjEdilebilir` | `garaj.push(k)` |

Çıktınızı `cozumler/BEKLENEN_CIKTI_COZUM.txt` ile karşılaştırın.

---

## 5. Kendini değerlendir

- [ ] Sınıf ile nesne arasındaki farkı araba örneğiyle anlatabilirim.
- [ ] `a3 = a1` satırından sonra kaç araba olduğunu ve nedenini açıklayabilirim (referans).
- [ ] Yapıcının ne zaman çalıştığını biliyorum; overload ile iki yapıcı yazabilirim.
- [ ] `public`, `protected`, `private` farkını söyleyebilirim.
- [ ] Sarmallama ile hızı 0–200 arasında tutabilirim.
- [ ] Bir sınıfı başka bir sınıftan türetip üst yapıcıyı çağırabilirim.
- [ ] `virtual` / `override` ile aynı çağrının farklı sonuç vermesini sağlayabilirim.
- [ ] Overload ile override farkını açıklayabilirim.
- [ ] Soyut sınıftan neden nesne üretilemediğini ve abstract metodun ne zorunluluğu getirdiğini biliyorum.
- [ ] Kalıtım, soyut sınıf ve arayüz arasında doğru seçimi yapabilirim.
- [ ] Aynı Araba sınıfını en az bir başka dilde okuyup farkları söyleyebilirim.
- [ ] Derleyici ile yorumlayıcının farkını açıklayabilirim.

---

## Ek: Sık karşılaşılan sorunlar

| Sorun | Çözüm |
|---|---|
| `dotnet` komutu bulunamıyor | .NET 10 **SDK** kurun (yalnız runtime yetmez), VS Code'u kapatıp açın. |
| Türkçe karakterler `?` görünüyor | `chcp 65001` yazın. Java'da: `java -Dstdout.encoding=UTF-8 ...` |
| `py` bulunamıyor | Python kurulumunda “Add to PATH” seçeneğini işaretleyin ya da `python` yazmayı deneyin. |
| Python'da `IndentationError` | Girinti bozulmuş. Aynı bloktaki satırlar aynı sayıda boşlukla başlamalı. |
| Ruby'de `syntax error, unexpected end` | Bir `def` ya da `class` için `end` eksik veya fazla. |
| PowerShell `npm`/`npx` çalıştırmıyor | `npm.cmd install`, `npx.cmd tsc ...` biçiminde yazın. |
| TypeScript'te TS4114 hatası | Üst sınıftaki metodu yeniden yazarken başına `override` yazın. |
| Komut “dosya bulunamadı” diyor | Terminalde paket kökünde olduğunuzu kontrol edin (`Get-ChildItem` ile `adimlar`, `csharp` klasörleri görünmeli). |
