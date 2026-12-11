from datetime import datetime, timedelta
from modul2.implementations import (
    AbonelikSiparisi,
    EkspresSiparis,
    HediyelikSiparis,
    IadeYoneticisi,
    KapidaOdeme,
    KuponYoneticisi,
    KurumsalSiparis,
    MagazadanTeslimSiparis,
    OnSiparis,
    SiparisServisi,
    StandartSiparis,
    TaksitliSiparis,
)
from modul2.repository import SiparisDeposu


# Modül sınıflarını örnek verilerle uçtan uca çalıştırır ve çıktı üretir.
def demo_calistir():
    depo = SiparisDeposu()
    servis = SiparisServisi(depo)
    kupon_yoneticisi = KuponYoneticisi()
    kupon_yoneticisi.kupon_tanimlama("HOSGELDIN10", 0.10, min_tutar=100.0)

    s1 = StandartSiparis(
        "SIP-101",
        "Nisanur Demir",
        [{"ad": "Kulaklık", "fiyat": 2200.0, "adet": 1}],
        datetime.now(),
    )
    s2 = EkspresSiparis(
        "SIP-102",
        "Beyza Bolat",
        [{"ad": "Tablet", "fiyat": 18000.0, "adet": 1}],
        datetime.now(),
        ekspres_ucreti=49.90,
    )
    s3 = KurumsalSiparis(
        "SIP-103",
        "Deniz Aktaş",
        [{"ad": "Dizüstü", "fiyat": 25000.0, "adet": 1}],
        datetime.now(),
        vergi_no="1234567890",
    )
    s4 = HediyelikSiparis(
        "SIP-104",
        "Ayşe Kaya",
        [{"ad": "Hoparlör", "fiyat": 1500.0, "adet": 1}],
        datetime.now(),
        hediye_notu="Doğum Günün Kutlu Olsun:)",
    )
    s5 = MagazadanTeslimSiparis(
        "SIP-105",
        "Fatma Şahin",
        [{"ad": "Mouse", "fiyat": 600.0, "adet": 3}],
        datetime.now(),
        sube_kodu="SUBE-01",
    )
    s6 = KapidaOdeme(
        "SIP-106",
        "Ada Korkmaz",
        [{"ad": "Kulaklık", "fiyat": 1800.0, "adet": 2}],
        odeme_tercihi="kart",
        teslimat_adresi="Atatürk Bulvarı No:45 Çankaya",
    )
    s7 = AbonelikSiparisi(
        "SIP-107",
        "Selin Kaya",
        [{"ad": "Güneş Depolama Paketi", "fiyat": 800.0, "adet": 1}],
        periyot="yillik",
        donem_sayisi=1,
    )
    s8 = OnSiparis(
        "SIP-108",
        "Ece Yıldız",
        [{"ad": "Yeni Nesil Oyun Konsolu", "fiyat": 20000.0, "adet": 1}],
        cikis_tarihi=datetime.now() + timedelta(days=45),
        kapora_orani=0.30,
    )
    s9 = TaksitliSiparis(
        "SIP-109",
        "Kerem Arslan",
        [{"ad": "Akıllı Televizyon", "fiyat": 12000.0, "adet": 1}],
        taksit_sayisi=6,
        banka_adi="Garanti BBVA",
    )

    for siparis in (s1, s2, s3, s4, s5, s6, s7, s8, s9):
        servis.siparis_olustur(siparis)

    iade_yoneticisi = IadeYoneticisi(depo)
    iade_yoneticisi.iade_talebi_olustur("IADE-01", "SIP-105", "Yanlış model seçimi yapıldı")
    iade_yoneticisi.iade_onayla("IADE-01")

    s6.tahsilati_onayla(s6.tutar_hesapla())
    kupon_yoneticisi.indirim_uygula(s2, "HOSGELDIN10")
    servis.siparis_onayla("SIP-101")
    servis.siparis_paketle("SIP-101")

    print("\n- TÜR BAZLI CİRO DAĞILIMI -")
    for tur, bilgi in servis.tur_bazli_ozet_cikar().items():
        print(f"{tur}: {bilgi['adet']} adet -> {bilgi['toplam_tutar']:.2f} TL")

    print("- SİPARİŞ ÖZETİ -")
    for siparis in depo.tumunu_getir():
        print(siparis.ozet_getir())

    rapor = servis.gunluk_rapor_olustur(datetime.now())
    print(f"Toplam Aktif Ciro: {rapor['toplam_gelir']:.2f} TL")


if __name__ == "__main__":
    demo_calistir()