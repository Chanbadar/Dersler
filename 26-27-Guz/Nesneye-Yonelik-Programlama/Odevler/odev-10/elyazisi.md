# NDP 10. Hafta Ek Pekiştirme Ödevi - El Yazısı (ELLE) Alanları

Bu dosya, `NDP_Hafta_10_Ek_Pekistirme_Odevi.docx` içindeki tüm **ELLE** alanlarına yazılacak cevapları belge sırasıyla içerir.

> **Not:** `Ad Soyad`, `Şube` (varsa `16008122022 / ...`) ve `Teslim Tarihi` alanlarını kendi bilgilerinle doldurmayı unutma.

---

## 1. Aşama - Kendi Delegate Türün

### İmza Uyumu Tablosu

| Metot | ELLE - Indirim’e atanır mı? | ELLE - Neden? |
|---|---|---|
| `int Kampanya(int tutar)` | **Evet** | Tek `int` parametre alır ve `int` döndürür; `Indirim` imzasıyla uyumludur. |
| `int Yuvarla(int t)` | **Evet** | Tek `int` parametre alır ve `int` döndürür; parametre adının farklı olması uyumu bozmaz. |
| `double Yarim(int tutar)` | **Hayır** | Dönüş tipi `double` olduğu için `int` bekleyen `Indirim` ile uyuşmaz (`CS0407`). |
| `int Topla(int a, int b)` | **Hayır** | İki parametre alır; `Indirim` tek `int` parametre bekler (`CS0123`). |
| `void Yaz(int tutar)` | **Hayır** | Değer döndürmez (`void`); `Indirim` `int` dönüş bekler (`CS0407`). |
| `int Uzunluk(string s)` | **Hayır** | Parametre tipi `string` olduğu için `int` bekleyen `Indirim` ile uyuşmaz (`CS0123`). |

### 1. Aşama - Tahmin Tablosu

| Çıktı Kalemi | Çalıştırmadan Önce ELLE Tahmin |
|---|---|
| Üç `Odeme` çağrısının sonuçları | `Yok: 1000`, `Öğrenci: 900`, `Sadık: 850` |
| `secili.Invoke(2000)` sonucu | `Seçili: 1850` (`secili` en son `Sadik` metodunu gösterdiği için `2000 - 150 = 1850`) |

### ELLE - `Odeme(1000, Ogrenci)` yerine `Odeme(1000, Ogrenci())` yazılırsa ne olur? Neden?
> Derleme hatası oluşur. `Ogrenci()` yazıldığında metodun kendisi (referansı) parametre olarak gönderilmez, bunun yerine `Ogrenci` metodu argümansız olarak çağrılmaya çalışılır. Hem `tutar` argümanı verilmediği için hata alınır (`CS7036`), hem de metot çağrısının sonucu bir `int` değer olduğu için `Indirim` delegate türüne dönüştürülemez.

### ELLE - `delegate` satırı bir metot mu, bir tür mü? `secili` değişkeni neyi tutar?
> `public delegate int Indirim(int tutar);` satırı bir metot değil, yeni bir **delegate türü (type)** tanımıdır. `secili` değişkeni ise bu imzaya uyan bir metodun referansını (adresini) tutar; bu sayede çalışma zamanında farklı metotlara (`Ogrenci`, `Sadik` gibi) atanabilir.

---

## 2. Aşama - Hazır Türler ve Çok Metotlu Delegate

### Türleri Okuma Tablosu

| Tür | ELLE - Aldığı | ELLE - Döndürdüğü | ELLE - Uyan bir metot imzası |
|---|---|---|---|
| `Action<string, int>` | `string, int` | `void` (yok) | `void Yazdir(string plaka, int tutar)` |
| `Func<string>` | Parametre yok | `string` | `string PlakaGetir()` |
| `Func<int, int, bool>` | `int, int` | `bool` | `bool Kontrol(int a, int b)` |
| `Action` | Parametre yok | `void` (yok) | `void Calistir()` |
| `Func<string, int>` | `string` | `int` | `int Uzunluk(string metin)` |

### ELLE - Değer Döndüren Çok Metotlu Delegate (`kural(1000)`) - Çıktıyı tahmin edin. Sonuç neden 900 ya da 1800 değildir?
> Tahmin edilen çıktı `2000`’dir. Çok metotlu delegate çağrıldığında listedeki tüm metotlar aynı girdiyle (`1000`) sırayla çalışır (`1000 - 100 = 900` ve `1000 * 2 = 2000`). İlk metodun çıktısı ikinciye aktarılmadığı için sonuç `1800` olmaz; çok metotlu delegate yalnızca **son eklenen** metodun dönüş değerini döndürdüğü için de `900` değil `2000` döner.

### 2. Aşama - Tahmin Tablosu

| Tahmin Edilecek Değer | ELLE Tahmin |
|---|---|
| `bildir("66A")` çağrısının yazdığı satırlar | `SMS: 66A`, `E-posta: 66A`, `Günlük: 66A` |
| `"Listede: …"` değeri | `Listede: 3` |
| `bildir?.Invoke("66B")` ve `bildir?.Invoke("66C")` satırları | `66B`: `SMS: 66B` ve `Günlük: 66B`; `66C`: çağrı yapılmaz, `Liste boş` yazar |
| `kural(1000)` sonucu | `2000` |

### ELLE - `Indirim k = Ogrenci; Func<int, int> f = k;` satırları derlenir mi? İmzalar aynıyken neden?
> Hayır, derlenmez (`CS0029`). C#’ta delegate türleri **isim temelli (nominal)** olarak değerlendirilir. Parametre ve dönüş tipleri aynı olsa bile `Indirim` ile `Func<int, int>` farklı türler olduğu için doğrudan birbirine atanamaz.

### ELLE - `bildir` değişkeninin türünde neden `?` var? `-=` sonrasındaki çağrılar neden `?.Invoke` ile yapılıyor?
> Listedeki tüm metotlar `-=` ile çıkarıldığında delegate değişkeni `null` olur; bu yüzden nullable (`Action<string>?`) tanımlanır. Değişken `null` iken doğrudan çağrılırsa `NullReferenceException` hatası oluşur; `?.Invoke(...)` ise yalnızca `null` değilse çağrı yaparak bu hatayı önler.

---

## 3. Aşama - Olay ve Olay İşleyicisi

### Olay İşleyicileri ve Akış Tahmin Tablosu

| Adım | ELLE - Beklenen Satırlar |
|---|---|
| `Tamamla("66A", 2)` | `Bakım tamamlandı: 66A`<br>`SMS: 66A`<br>`Kayıt: 66A`<br>`Fatura: 66A 1000 TL (Gönderen: Servis)` |
| `SmsGonder` kaldırıldıktan sonra `Tamamla("66B", 3)` | `Bakım tamamlandı: 66B`<br>`Kayıt: 66B`<br>`Fatura: 66B 1500 TL (Gönderen: Servis)` |

### ELLE - `SmsGonder`’in imzası hangi delegate türüne uyuyor? Olay işleyicisi neden sıradan bir metot sayılır?
> `SmsGonder(string plaka)` metodu `string` parametre alıp `void` döndürdüğü için `Action<string>` delegate türüne uyar. Olay işleyicisi özel bir söz dizimiyle yazılmaz; yalnızca olayın delegate imzasına uyan ve olaya `+=` ile abone edilen normal bir metottur.

### 3. Aşama - Derleme Deneyleri (`ELLE - Derlenir mi?` sütunu)
*(Not: "Derleyicinin Söylediği (Kısaca)" sütunu `.docx` dosyasına zaten dolduruldu.)*

| Satır | ELLE - Derlenir mi? |
|---|---|
| `servis.BakimBitti += KmYaz;` | **Hayır** |
| `servis.BakimBitti += SmsGonder();` | **Hayır** |
| `servis.BakimBitti = null;` | **Hayır** |
| `servis.BakimBitti("66C");` | **Hayır** |
| `servis.FaturaHazir += (s, e) => Console.WriteLine(e.Tutar);` | **Evet** |

### ELLE - `BakimBitti` bir `event` değil de `public Action<string>?` alanı olsaydı, tablodaki hangi satırlar derlenirdi? Bu neden tehlikelidir?
> `servis.BakimBitti = null;` ve `servis.BakimBitti("66C");` satırları da derlenirdi (son satırla birlikte toplam 3 satır). Bu tehlikelidir çünkü sınıf dışındaki kodlar `= null` veya `=` atamasıyla diğer abonelerin kayıtlarını tamamen silebilir ve sınıfın kontrolü dışında olayı doğrudan tetikleyebilir (kapsülleme bozulur).

### ELLE - `FaturaYaz`’daki `sender` ve `e` parametreleri bu akışta neyi taşır?
> `sender` olayı tetikleyen `Servis` nesnesini (`this`) taşır (`sender?.GetType().Name` bu nedenle `"Servis"` döner). `e` ise olaya ait verileri taşıyan `FaturaBilgisi` nesnesidir (`Plaka` ve `Tutar` bilgilerini içerir).

---

## Çağrı Listesi İzleme ve Teslim Kontrolü

### Çağrı Listesi İzleme Tablosu (`ELLE - Çağrı Listesi (Sırasıyla)` sütunu)
*(Not: "Ekrana Yazılan" sütunu `.docx` dosyasına zaten dolduruldu.)*

| Satır | ELLE - Çağrı Listesi (Sırasıyla) |
|---|---|
| `Action<string>? a = Sms;` | `[Sms]` |
| `a += Gunluk;` | `[Sms, Gunluk]` |
| `a += Sms;` | `[Sms, Gunluk, Sms]` |
| `a -= Sms;` | `[Sms, Gunluk]` *(Not: `-=` listedeki **son** eşleşen `Sms` kaydını siler)* |
| `a?.Invoke("66D");` | `[Sms, Gunluk]` *(Önce `Sms`, sonra `Gunluk` çalışır)* |

### ELLE - Aynı olay işleyicisi bir `event`’e yanlışlıkla iki kez bağlanırsa ne olur?
> Metot çağrı listesine iki kez eklenir ve olay tetiklendiğinde o olay işleyicisi **iki kez arka arkaya çalışır** (örneğin aynı bildirim iki kez gönderilir). Abonelikten `-=` ile tek sefer çıkıldığında yalnızca son eklenen kopya silinir, diğer abonelik kalır.
