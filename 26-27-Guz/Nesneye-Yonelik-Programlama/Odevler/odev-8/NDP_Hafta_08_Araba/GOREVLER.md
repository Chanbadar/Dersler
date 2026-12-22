# 8. Hafta — Uygulama Görevleri (kısa liste)

Ayrıntılı adımlar ve açıklamalar `UYGULAMA_FOYU.md` dosyasındadır. Görevleri önce **C#** tam programında (`csharp/Program.cs`), sonra seçtiğiniz **ikinci bir dilde** yapın. Çözümler `cozumler/` klasöründedir.

| Görev | Konu | İstenen | Beklenen çıktı |
|---|---|---|---|
| 1 | Nesne | `Renault` arabası oluştur; 120 hızlan, 40 fren yap, bilgisini yaz | `Renault \| hız: 80 km/s` |
| 2 | Sarmallama | `Hizlan` metoduna negatif sayı gelirse hız değişmesin | `Hizlan(-50)` sonrası yine `80 km/s` |
| 3 | Kalıtım + soyut sınıf | `Tasit`'ten türeyen `Kamyon`: `yuk` alanı, `YukYaz()`, kendi kornası | `Ford yük: 12 ton` |
| 4 | Çok biçimlilik | Kamyonu `garaj` listesine ekle, döngüyü değiştirmeden çalıştır | `Ford: Düüüt!` |
| 5 | Arayüz | Taşıt olmayan ama şarj edilebilen `Laptop` sınıfı | `Laptop şarj oldu: %100` |
| 6 | İkinci dil | Görev 3 ve 5'i başka bir dilde yaz | `cozumler/BEKLENEN_CIKTI_COZUM.txt` |

**Kendini kontrol et**
1. Python'da `a1._hiz = -40` yazarsak ne olur? C#'ta `a1.hiz = -40` yazarsak?
2. `Kamyon` sınıfında `KornaCal()` metodunu yazmazsak ne olur? Neden?
3. `Araba a3 = a1;` satırından sonra kaç araba vardır?
4. Soyut sınıf ile arayüz arasındaki iki farkı söyleyin.
