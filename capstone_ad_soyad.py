"""Mikroservis günlüklerini doğrulayan ve JSON denetim raporu üreten ajan.

Referans çözüm: ornek_cozum_referansi.py.
Çalıştırma: python capstone_ad_soyad.py (Python 3.12 veya üzeri).
"""

import json
import sys
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory

type LogKaydi = dict[str, str | int]
type RaporOzeti = dict[str, int]
type DenetimRaporu = dict[str, str | int | RaporOzeti | list[LogKaydi]]

ZAMAN_BICIMI = "%Y-%m-%d %H:%M:%S"


class LogFormatHatasi(Exception):
    """Bir günlük kaydı eksik, hatalı türde veya geçersiz seviyedeyse fırlatılır."""


class KurumsalDenetimAjani:
    """Günlük kayıtlarını toplar, analiz eder ve denetim raporuna dönüştürür."""

    def __init__(self, ajan_adi: str = "Aegis-Denetim-Botu") -> None:
        """Ajanı boş bir kayıt listesi ve izin verilen seviyelerle başlatır."""
        self.ajan_adi = ajan_adi
        self._loglar: list[LogKaydi] = []
        self.izin_verilen_seviyeler = ("INFO", "WARNING", "ERROR", "CRITICAL")

    def log_ekle(self, servis: str, seviye: str, mesaj: str) -> None:
        """Alanları doğrular ve geçerli kaydı güncel zaman damgasıyla ekler."""
        for alan, deger in (("servis", servis), ("seviye", seviye), ("mesaj", mesaj)):
            if not isinstance(deger, str) or not deger.strip():
                raise LogFormatHatasi(f"'{alan}' alanı boş olmayan bir metin olmalıdır.")

        seviye_temiz = seviye.strip().upper()
        if seviye_temiz not in self.izin_verilen_seviyeler:
            izin_verilenler = ", ".join(self.izin_verilen_seviyeler)
            raise LogFormatHatasi(
                f"Geçersiz log seviyesi: {seviye!r}. İzin verilen seviyeler: {izin_verilenler}."
            )

        self._loglar.append({
            "zaman": datetime.now().strftime(ZAMAN_BICIMI),
            "seviye": seviye_temiz,
            "servis": servis.strip(),
            "mesaj": mesaj.strip(),
        })

    def json_dosyasindan_yukle(self, dosya_yolu: str | Path) -> int:
        """JSON listesindeki geçerli kayıtları ekler ve eklenen kayıt sayısını verir."""
        yol = Path(dosya_yolu)
        try:
            with yol.open(encoding="utf-8") as dosya:
                ham_veriler = json.load(dosya)
        except FileNotFoundError:
            print(f"Uyarı: '{yol}' dosyası bulunamadı.")
            return 0
        except (OSError, UnicodeError, json.JSONDecodeError) as hata:
            print(f"Uyarı: '{yol}' dosyası okunamadı: {hata}")
            return 0

        if not isinstance(ham_veriler, list):
            print(f"Uyarı: '{yol}' dosyasının kökünde bir JSON listesi bekleniyor.")
            return 0

        eklenen_sayi = 0
        for sira, kayit in enumerate(ham_veriler, start=1):
            try:
                if not isinstance(kayit, dict):
                    raise LogFormatHatasi("Kayıt bir JSON nesnesi olmalıdır.")
                eksik_alanlar = [alan for alan in ("servis", "seviye", "mesaj") if alan not in kayit]
                if eksik_alanlar:
                    raise LogFormatHatasi(f"Eksik alanlar: {', '.join(eksik_alanlar)}.")
                self.log_ekle(kayit["servis"], kayit["seviye"], kayit["mesaj"])
            except LogFormatHatasi as hata:
                print(f"Uyarı: {sira}. kayıt atlandı. {hata}")
            else:
                eklenen_sayi += 1

        return eklenen_sayi

    def kritik_olaylari_filtrele(self) -> list[LogKaydi]:
        """ERROR ve CRITICAL kayıtlarının kopyalarını giriş sırasıyla döndürür."""
        return [log.copy() for log in self._loglar if log["seviye"] in ("ERROR", "CRITICAL")]

    def seviye_dagilim_istatistigi(self) -> RaporOzeti:
        """Kayıt bulunmayan seviyeler de dahil olmak üzere dört seviyeyi sayar."""
        dagilim = {seviye: 0 for seviye in self.izin_verilen_seviyeler}
        for log in self._loglar:
            dagilim[str(log["seviye"])] += 1
        return dagilim

    def denetim_raporu_olustur(self) -> DenetimRaporu:
        """Rapor zamanını, ajan adını, sayaçları ve kritik olayları bir araya getirir."""
        return {
            "rapor_zamani": datetime.now().strftime(ZAMAN_BICIMI),
            "ajan_adi": self.ajan_adi,
            "toplam_olay_sayisi": len(self._loglar),
            "seviye_dagilimi": self.seviye_dagilim_istatistigi(),
            "kritik_olaylar": self.kritik_olaylari_filtrele(),
        }

    def diske_kaydet(self, cikti_dosyasi: str | Path = "denetim_raporu.json") -> bool:
        """Raporu UTF-8 olarak kaydeder ve yazma işleminin sonucunu döndürür."""
        hedef = Path(cikti_dosyasi)
        try:
            # Önce geçici dosyaya yazarak kesintide mevcut raporu koru.
            with TemporaryDirectory(dir=hedef.parent) as gecici_klasor:
                gecici_dosya = Path(gecici_klasor) / hedef.name
                with gecici_dosya.open("w", encoding="utf-8") as dosya:
                    json.dump(self.denetim_raporu_olustur(), dosya, ensure_ascii=False, indent=4)
                    dosya.write("\n")
                gecici_dosya.replace(hedef)
        except (OSError, UnicodeError) as hata:
            print(f"Rapor diske yazılamadı: {hata}")
            return False
        return True

    def terminal_ozeti_yazdir(self) -> None:
        """Seviye dağılımını ve kritik olay sayısını çerçeveli tabloda gösterir."""
        dagilim = self.seviye_dagilim_istatistigi()
        cizgi = "=" * 65
        ayirici = "-" * 65
        print(f"\n{cizgi}")
        print(f"KURUMSAL DENETİM RAPORU - {self.ajan_adi}")
        print(f"Rapor Tarihi: {datetime.now().strftime(ZAMAN_BICIMI)}")
        print(f"Toplam Taranan Olay: {len(self._loglar)}")
        print(ayirici)
        print("SEVİYE DAĞILIM TABLOSU")
        for seviye, adet in dagilim.items():
            cubuk = "█" * (adet * 2) or "-"
            print(f"  {seviye:<10} | {adet:>4} adet | {cubuk}")
        print(ayirici)
        print(f"Kritik olay sayısı (ERROR ve CRITICAL): {dagilim['ERROR'] + dagilim['CRITICAL']}")
        print(cizgi)


def main() -> int:
    """Örnek günlükleri işler, özel hatayı sınar ve denetim raporunu kaydeder."""
    yeniden_yapilandir = getattr(sys.stdout, "reconfigure", None)
    if yeniden_yapilandir is not None:
        yeniden_yapilandir(encoding="utf-8")

    klasor = Path(__file__).resolve().parent
    ajan = KurumsalDenetimAjani(ajan_adi="Aegis-Denetim-Botu-V1")
    ham_dosya = klasor / "ornek_ham_olaylar.json"
    yuklenen = ajan.json_dosyasindan_yukle(ham_dosya)
    print(f"'{ham_dosya.name}' dosyasından {yuklenen} adet günlük kaydı yüklendi.")

    ajan.log_ekle("Odeme-Gecidi-Servisi", "CRITICAL", "Banka provizyon sunucusu zaman aşımına uğradı!")
    ajan.log_ekle("Kimlik-Dogrulama-Servisi", "INFO", "Kullanıcı 1042 güvenli oturum açtı.")

    try:
        ajan.log_ekle("Fatura-Servisi", "TANIMSIZ_SEVIYE", "Geçersiz seviye denemesi.")
    except LogFormatHatasi as hata:
        print(f"LogFormatHatasi beklendiği gibi yakalandı: {hata}")
    else:
        print("Hata: Geçersiz seviyeli kayıt kabul edildi.")
        return 1

    ajan.terminal_ozeti_yazdir()
    cikis_yolu = klasor / "denetim_raporu.json"
    if not ajan.diske_kaydet(cikis_yolu):
        return 1
    print(f"Denetim raporu '{cikis_yolu.name}' olarak kaydedildi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
