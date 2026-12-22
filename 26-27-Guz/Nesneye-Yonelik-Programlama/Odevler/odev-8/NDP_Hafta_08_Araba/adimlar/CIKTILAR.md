# Adım adım örnekler: komutlar ve beklenen çıktılar

Her adım beş dilde aynı çıktıyı verir. Komutlar paket kökünde çalıştırılır.

| Dil | Komut (N yerine adım numarası) |
|---|---|
| C# | `dotnet run --project adimlar/csharp/adimN` |
| Java | `java adimlar/java/adimN/AdimN.java` |
| Python | `py -3 adimlar/python/adimN.py` |
| Ruby | `ruby adimlar/ruby/adimN.rb` |
| TypeScript | bir kez `npx tsc -p adimlar/typescript`, sonra `node adimlar/typescript/dist/adimN.js` |

## Adım 1: Sınıf, nesne ve metot

```
Bip bip!
```

## Adım 2: Alan, iki nesne ve referans

```
Marka: Toyota
Marka: Fiat
Marka: Toyota Corolla
```

## Adım 3: Yapıcı ve aşırı yükleme / varsayılan değer

```
Marka: Toyota
Marka: Markasız
```

## Adım 4: Erişim belirteçleri ve sarmallama

```
Toyota | hız: 50 km/s
Toyota | hız: 200 km/s
Toyota | hız: 0 km/s
```

## Adım 5: Kalıtım

```
Togg | hız: 30 km/s
Togg şarj: %80
```

## Adım 6: virtual / override ve çok biçimlilik

```
Toyota: Bip bip!
Togg: Bip! (sessiz motor)
```

## Adım 7: Soyut sınıf (abstract)

```
Opel | hız: 40 km/s
Opel: Bip bip!
```

## Adım 8: Arayüz (interface)

```
Togg şarj oldu: %100
Telefon şarj oldu: %100
```
