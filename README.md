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

## Proje isterleri

| İster | Kodda karşılandığı yer | Çıktı |
| --- | --- | --- |
| Python 3.12+ ve PEP 695 ile veri modellerini tanımlamak | [`LogKaydi`](./capstone_ad_soyad.py#L13), [`RaporOzeti`](./capstone_ad_soyad.py#L14), [`DenetimRaporu`](./capstone_ad_soyad.py#L15) | Günlük kaydı, seviye dağılımı ve nihai rapor için üç tip tanımı. |
| Kayıtları bir sınıf içinde tutmak ve eklerken doğrulamak | [`KurumsalDenetimAjani`](./capstone_ad_soyad.py#L24), [`log_ekle`](./capstone_ad_soyad.py#L33) | Ajanın korumalı `_loglar` listesinde zaman, seviye, servis ve mesaj alanlarını taşıyan geçerli kayıtlar. Geçersiz kayıtta `LogFormatHatasi`. |
| Ham kayıtları JSON’dan güvenle yüklemek | [`json_dosyasindan_yukle`](./capstone_ad_soyad.py#L53) | Örnek dosyadan 8 kayıt yüklenir. Hatalı kayıtlar atlanır ve terminalde uyarı görünür. Eksik veya okunamayan dosyada 0 döner. |
| Kritik olayları liste üreteciyle ayırmak | [`kritik_olaylari_filtrele`](./capstone_ad_soyad.py#L86) | `kritik_olaylar` listesinde 2 `ERROR` ve 2 `CRITICAL` kaydı. |
| Her seviyedeki kayıtları saymak | [`seviye_dagilim_istatistigi`](./capstone_ad_soyad.py#L90) | Örnek rapordaki `seviye_dagilimi` alanında 4 `INFO`, 2 `WARNING`, 2 `ERROR` ve 2 `CRITICAL`. |
| Terminalde çerçeveli özet göstermek | [`terminal_ozeti_yazdir`](./capstone_ad_soyad.py#L123) | Seviye dağılımını çubuklarla gösteren, 10 toplam olayı ve 4 kritik olayı belirten tablo. |
| Denetim raporunu oluşturmak ve kaydetmek | [`denetim_raporu_olustur`](./capstone_ad_soyad.py#L97), [`diske_kaydet`](./capstone_ad_soyad.py#L107) | Rapor zamanı, ajan adı, toplam olay sayısı, seviye dağılımı ve kritik olayları içeren [denetim_raporu.json](./denetim_raporu.json). UTF-8 kodlanır ve dört boşlukla girintilenir. |
| Normal akışı ve bilinçli hata senaryosunu göstermek | [`main`](./capstone_ad_soyad.py#L142), [`__main__`](./capstone_ad_soyad.py#L173) | 8 örnek kayda 2 yeni olay eklenir. `TANIMSIZ_SEVIYE` reddedilir ve `LogFormatHatasi` yakalandığı terminalde gösterilir. |

## Değerlendirme ölçütleri

*Kaynak: Capstone Proje Görev ve Değerlendirme Kılavuzu, sayfa 3.*

| Ölçüt | Azami puan | Projede nasıl karşılanıyor? |
| --- | ---: | --- |
| Mimari Tasarım ve OOP | 30 | [`KurumsalDenetimAjani`](./capstone_ad_soyad.py#L24) kayıtları korumalı `_loglar` listesinde tutar. Yükleme, doğrulama, filtreleme, sayım ve raporlama ayrı metotlarda yürütülür. |
| Tip Güvenliği ve Belirteçler | 20 | [`LogKaydi`](./capstone_ad_soyad.py#L13), [`RaporOzeti`](./capstone_ad_soyad.py#L14) ve [`DenetimRaporu`](./capstone_ad_soyad.py#L15) PEP 695 sözdizimiyle tanımlanır. Metot parametreleri ve dönüş değerleri tip belirteçleri taşır. |
| Hata Yönetimi ve Dayanıklılık | 25 | [`LogFormatHatasi`](./capstone_ad_soyad.py#L20) geçersiz seviye, yanlış tür ve eksik alanlarda fırlatılır. [`json_dosyasindan_yukle`](./capstone_ad_soyad.py#L53) hatalı kayıtları uyarıyla atlar, eksik veya okunamayan dosyalarda 0 döndürür. |
| Veri Saklama ve Analiz | 15 | Girdi `json.load()` ile okunur. [`kritik_olaylari_filtrele`](./capstone_ad_soyad.py#L86) yalnızca `ERROR` ve `CRITICAL` olaylarını liste üreteciyle seçer. [`diske_kaydet`](./capstone_ad_soyad.py#L107) raporu `json.dump()` ile UTF-8, `ensure_ascii=False` ve `indent=4` kullanarak yazar. |
| Test Kapsamı ve Belgeleme | 10 | [`__main__`](./capstone_ad_soyad.py#L173) üzerinden başlayan senaryo örnek kayıtları yükler, iki yeni olay ekler ve bilerek verilen geçersiz seviyenin yakalandığını gösterir. Sınıf ve metotların açıklama metinleri (`docstring`) vardır. |
| **Toplam** | **100** | **Geçme notu 70/100.** |

## Dosyalar ve teslim

| Dosya | İşlev |
| --- | --- |
| `capstone_ad_soyad.py` | Ajanın kaynak kodu ve örnek çalıştırma akışı |
| `ornek_ham_olaylar.json` | Sekiz örnek günlük kaydı |
| `denetim_raporu.json` | Programın oluşturduğu UTF-8 denetim raporu |

Teslim için Python dosyasındaki `ad_soyad` bölümünü kendi adın ve soyadınla değiştir. Dosyayı yeni adıyla çalıştır ve kılavuzda belirtilen iki dosyayı gönder. Bu dosyalar, yeniden adlandırdığın Python kaynak kodu ve son çalıştırmada üretilen `denetim_raporu.json` raporudur.

## Teslim kontrol listesi

*Kaynak: Capstone Proje Görev ve Değerlendirme Kılavuzu, sayfa 3.*

- [x] **Program doğrudan ve hatasız çalışıyor.** Python 3.12 ile doğrulandı. Örnek çalıştırma 10 olay işledi ve 4 kritik olay gösterdi.
- [x] **Rapor geçerli JSON ve Türkçe karakterleri koruyor.** Üretilen [denetim_raporu.json](./denetim_raporu.json) dosyası açılıp doğrulandı.
- [x] **Geçersiz seviye için `LogFormatHatasi` yakalanıyor.** Bilerek verilen `TANIMSIZ_SEVIYE` reddedildi ve sonuç terminalde gösterildi.
- [ ] **Python dosyası öğrencinin adı ve soyadıyla adlandırıldı.** Teslimden önce `capstone_ad_soyad.py` dosyasındaki `ad_soyad` bölümünü kendi adın ve soyadınla değiştir. `ornek_ham_olaylar.json` aynı klasördeyken programı yeni dosya adıyla tekrar çalıştır. Yeniden adlandırdığın `.py` dosyasını ve son çalıştırmanın ürettiği `denetim_raporu.json` dosyasını teslim et.
