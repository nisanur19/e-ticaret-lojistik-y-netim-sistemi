from datetime import datetime, timedelta
from modul2 import (
    StandartSiparis,
    EkspresSiparis,
    KurumsalSiparis,
    HediyelikSiparis,
    MagazadanTeslimSiparis,
    KapidaOdeme,
    SiparisDeposu,
    SiparisServisi,
    AbonelikSiparisi,
    OnSiparis,
)
def demo_calistir():
    depo = SiparisDeposu()
    servis = SiparisServisi(depo)
    s1 = StandartSiparis("SIP-101", "Nisanur Demir", [{"ad": "Kulaklık", "fiyat": 2200.0, "adet": 1}])
    s2 = EkspresSiparis("SIP-102", "Beyza Bolat", [{"ad": "Tablet", "fiyat": 18000.0, "adet": 1}], ayni_gun_teslimat=True)
    s3 = KurumsalSiparis("SIP-103", "Deniz Aktaş", [{"ad": "Dizüstü", "fiyat": 25000.0, "adet": 1}], "1234567890")
    s4 = HediyelikSiparis("SIP-104", "Ayşe Kaya", [{"ad": "Hoparlör", "fiyat": 1500.0, "adet": 1}], "Doğum Günün Kutlu Olsun:)")
    s5 = MagazadanTeslimSiparis("SIP-105", "Fatma Şahin", [{"ad": "Mouse", "fiyat": 600.0, "adet": 3}], "IST01")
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
    for siparis in (s1, s2, s3, s4, s5, s6, s7, s8):
        servis.siparis_olustur(siparis)
    s6.tahsilati_onayla(s6.toplam_tutar)
    servis.siparise_kupon_uygula("SIP-102", "HOSGELDIN10")
    servis.durum_guncelle("SIP-101", "kargoda")
    print("- SİPARİŞ ÖZETİ -")
    for siparis in depo.tumunu_getir():
        print(siparis.ozet_getir())
    print(f"Toplam Aktif Ciro: {servis.toplam_ciro_hesapla():.2f} TL")
if __name__ == "__main__":
    demo_calistir()