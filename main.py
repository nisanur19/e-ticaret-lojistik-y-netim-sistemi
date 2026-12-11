from datetime import datetime
from modul1 import DepoRepository, DepoServisi, StandartUrun
from modul2 import (
    SiparisDeposu,
    SiparisServisi,
    StandartSiparis,
    EkspresSiparis,
    KuponYoneticisi,
    IadeYoneticisi,
)


# Modül 1 stok servisi ile Modül 2 sipariş, kupon ve iade akışını çalıştırır.
def sistem_calistir():
    depo_repo = DepoRepository()
    depo_servisi = DepoServisi(depo_repo)

    siparis_deposu = SiparisDeposu()
    siparis_servisi = SiparisServisi(siparis_deposu)
    kupon_yoneticisi = KuponYoneticisi()
    iade_yoneticisi = IadeYoneticisi(siparis_deposu)

    kupon_yoneticisi.kupon_tanimlama("HOSGELDIN10", 0.10, min_tutar=100.0)

    urun1 = StandartUrun("URN-01", "Kablosuz Kulaklık", 2200.0, 15)
    urun2 = StandartUrun("URN-02", "Mekanik Klavye", 1800.0, 10)
    depo_servisi.urun_ekle(urun1)
    depo_servisi.urun_ekle(urun2)

    # Modül 2 sipariş onayında Modül 1 stoklarını kontrol edip düşer.
    def stok_kontrol_ve_dus(siparis_urunleri):
        for kalem in siparis_urunleri:
            depo_servisi.stok_dus(kalem["ad"], kalem["adet"])

    s1 = StandartSiparis(
        "SIP-101",
        "Nisanur Demir",
        [{"ad": "Kablosuz Kulaklık", "fiyat": 2200.0, "adet": 2}],
        datetime.now(),
    )
    s2 = EkspresSiparis(
        "SIP-102",
        "Beyza Bolat",
        [{"ad": "Mekanik Klavye", "fiyat": 1800.0, "adet": 1}],
        datetime.now(),
        ekspres_ucreti=49.90,
    )

    siparis_servisi.siparis_olustur(s1)
    siparis_servisi.siparis_olustur(s2)

    kupon_sonucu = kupon_yoneticisi.indirim_uygula(s1, "HOSGELDIN10")
    print(f"Kupon uygulandı ({s1.siparis_id}): Yeni tutar {kupon_sonucu['yeni_tutar']:.2f} TL")

    siparis_servisi.siparis_onayla("SIP-101", stok_kontrolcu=stok_kontrol_ve_dus)
    siparis_servisi.siparis_paketle("SIP-101")

    iade_talebi = iade_yoneticisi.iade_talebi_olustur("IADE-01", "SIP-102", "Ürün beklentiyi karşılamadı")
    iade_yoneticisi.iade_onayla(iade_talebi["talep_id"])

    print("- SİPARİŞ ÖZETLERİ -")
    for siparis in siparis_deposu.tumunu_getir():
        print(siparis.ozet_getir())


if __name__ == "__main__":
    sistem_calistir()