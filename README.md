# Capstone · Kurumsal Log Denetim Ajanı

Python ile yazılan denetim ajanı, mikroservis günlüklerini JSON dosyasından okur ve doğrular. `ERROR` ve `CRITICAL` kayıtlarını ayırır, seviye dağılımını terminalde gösterir ve bir JSON denetim raporu üretir.

## Gereksinimler

- Python 3.12 veya üzeri
- Proje Python standart kütüphanesini kullanır. Ek paket kurulumu gerekmez.

## Çalıştırma

Bu depoyu indirip terminalde proje klasörünü aç. `ornek_ham_olaylar.json` dosyasını Python dosyasıyla aynı klasörde tut.

**Windows (PowerShell)**

```powershell
py -3 --version
py -3 .\capstone_ad_soyad.py
```

**macOS ve Linux**

```bash
python3 --version
python3 capstone_ad_soyad.py
```

İlk komut Python 3.12 veya üzerini göstermeli. Kullandığın komut eski bir Python sürümünü açıyorsa, örneğin Windows’ta `py -3.14` veya macOS’ta `python3.14` ile yüklü olan uygun sürümü seçebilirsin.

Örnek çalıştırma, dosyadan sekiz olay okur ve iki yeni olay ekler. Konsolda **10 toplam olay**, **4 kritik olay** ve bilerek verilen geçersiz seviyenin `LogFormatHatasi` ile yakalandığını bildiren mesaj görünür. Seviye dağılımı `INFO: 4`, `WARNING: 2`, `ERROR: 2` ve `CRITICAL: 2` olur.

Program `denetim_raporu.json` dosyasını Python dosyasının yanına yazar. Yeniden çalıştırınca rapor ve zaman damgaları güncellenir. Eksik alanlı veya geçersiz kayıtlar uyarıyla atlanır.

## Dosyalar ve teslim

| Dosya | İşlev |
| --- | --- |
| `capstone_ad_soyad.py` | Ajanın kaynak kodu ve örnek çalıştırma akışı |
| `ornek_ham_olaylar.json` | Sekiz örnek günlük kaydı |
| `denetim_raporu.json` | Programın oluşturduğu UTF-8 denetim raporu |

Teslim için Python dosyasındaki `ad_soyad` bölümünü kendi adın ve soyadınla değiştir. Dosyayı yeni adıyla çalıştır ve kılavuzda belirtilen iki dosyayı gönder. Bu dosyalar, yeniden adlandırdığın Python kaynak kodu ve son çalıştırmada üretilen `denetim_raporu.json` raporudur.
