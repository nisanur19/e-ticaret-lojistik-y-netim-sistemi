import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from modul2 import (
    StandartSiparis,
    EkspresSiparis,
    KurumsalSiparis,
    HediyelikSiparis,
    MagazadanTeslimSiparis,
    KapidaOdeme,
    AbonelikSiparisi,
    OnSiparis,
    SiparisDeposu,
    SiparisServisi,
    TaksitliSiparis,
    IadeYoneticisi,
    KuponYoneticisi,
)


# Sipariş alt sınıfları, depo, servisler ve iade akışını test eder.
class TestModul2(unittest.TestCase):
    # Her test öncesi örnek ürün listesi, depo ve servisi hazırlar.
    def setUp(self):
        self.ornek_urun = [{"ad": "Test Ürünü", "fiyat": 1000.0, "adet": 1}]
        self.tarih = datetime(2026, 12, 11, 12, 0, 0)
        self.depo = SiparisDeposu()
        self.servis = SiparisServisi(self.depo)

    # Standart sipariş tutar hesaplama ve teslimat günü doğrulamasını test eder.
    def test_standart_siparis(self):
        s1 = StandartSiparis("TST-01", "Nisanur Demir", self.ornek_urun, self.tarih, teslimat_gunu=3)
        s2 = StandartSiparis("TST-02", "Nisanur Demir", [{"ad": "Kablo", "fiyat": 200.0, "adet": 1}], self.tarih, teslimat_gunu=2)
        self.assertEqual(s1.tutar_hesapla(), 1000.0)
        self.assertEqual(s2.tutar_hesapla(), 200.0)
        with self.assertRaises(ValueError):
            s1.teslimat_gunu = 0

    # Ekspres sipariş tutar hesaplama ve negatif ücret kontrolünü test eder.
    def test_ekspres_siparis(self):
        s1 = EkspresSiparis("TST-03", "Beyza Bolat", self.ornek_urun, self.tarih, ekspres_ucreti=49.90)
        self.assertEqual(s1.tutar_hesapla(), 1049.90)
        with self.assertRaises(ValueError):
            EkspresSiparis("TST-04", "Beyza Bolat", self.ornek_urun, self.tarih, ekspres_ucreti=-10.0)

    # Kurumsal sipariş indirim tutarı ve indirim oranı sınırını test eder.
    def test_kurumsal_siparis(self):
        siparis = KurumsalSiparis("TST-05", "Deniz Aktaş", self.ornek_urun, self.tarih, indirim_orani=0.15, vergi_no="1234567890")
        self.assertEqual(siparis.tutar_hesapla(), 850.0)
        with self.assertRaises(ValueError):
            KurumsalSiparis("TST-06", "Hatalı Firma", self.ornek_urun, self.tarih, indirim_orani=0.75)

    # Hediyelik sipariş paketleme ücreti ve hediye notu uzunluk sınırını test eder.
    def test_hediyelik_siparis(self):
        siparis = HediyelikSiparis("TST-07", "Ayşe Kaya", self.ornek_urun, self.tarih, hediye_notu="Mutlu yıllar!", paketleme_ucreti=29.90)
        self.assertEqual(siparis.tutar_hesapla(), 1029.90)
        with self.assertRaises(ValueError):
            HediyelikSiparis("TST-08", "Ayşe Kaya", self.ornek_urun, self.tarih, hediye_notu="x" * 201)

    # Mağazadan teslim sipariş şube kodu ve teslim kodu doğrulamalarını test eder.
    def test_magazadan_teslim_siparis(self):
        siparis = MagazadanTeslimSiparis("TST-09", "Fatma Şahin", self.ornek_urun, self.tarih, sube_kodu="SUBE-01", teslim_kodu="123456")
        self.assertEqual(siparis.tutar_hesapla(), 1000.0)
        with self.assertRaises(ValueError):
            MagazadanTeslimSiparis("TST-10", "Fatma Şahin", self.ornek_urun, self.tarih, sube_kodu="IST01")

    # Kapıda ödeme tutarı, tahsilat onayı ve sepet limiti kontrolünü test eder.
    def test_kapida_odeme(self):
        siparis = KapidaOdeme(
            "TST-11",
            "Ada Korkmaz",
            self.ornek_urun,
            siparis_tarihi=self.tarih,
            odeme_tercihi="kart",
            teslimat_adresi="Atatürk Bulvarı No:45 Çankaya",
        )
        self.assertEqual(siparis.tutar_hesapla(), 1027.0)
        self.assertTrue(siparis.tahsilati_onayla(1027.0))
        with self.assertRaises(ValueError):
            KapidaOdeme(
                "TST-12",
                "Limit Üstü",
                [{"ad": "Pahalı", "fiyat": 7000.0, "adet": 1}],
                siparis_tarihi=self.tarih,
                odeme_tercihi="nakit",
                teslimat_adresi="Atatürk Bulvarı No:45 Çankaya",
            )

    # Abonelik siparişi indirimli tutarı ve dondurma işlemini test eder.
    def test_abonelik_siparisi(self):
        abonelik = AbonelikSiparisi("TST-13", "Selin Kaya", self.ornek_urun, siparis_tarihi=self.tarih, periyot="yillik", donem_sayisi=1)
        self.assertEqual(abonelik.tutar_hesapla(), 800.0)
        self.assertTrue(abonelik.aboneligi_dondur())
        self.assertFalse(abonelik.abonelik_aktif)

    # Ön sipariş erken rezervasyon indirimi, kapora ve bakiye hesaplarını test eder.
    def test_on_siparis(self):
        siparis_tarihi = datetime(2026, 12, 1)
        cikis_tarihi = siparis_tarihi + timedelta(days=45)
        on_siparis = OnSiparis(
            "TST-14",
            "Ece Yıldız",
            self.ornek_urun,
            cikis_tarihi=cikis_tarihi,
            siparis_tarihi=siparis_tarihi,
            kapora_orani=0.30,
        )
        self.assertEqual(on_siparis.tutar_hesapla(), 920.0)
        self.assertEqual(on_siparis.kapora_tutari_hesapla(), 276.0)
        self.assertEqual(on_siparis.kalan_bakiye_hesapla(), 644.0)

    # Servis akışı, kupon uygulaması, durum geçişi ve JSON kalıcılığını test eder.
    def test_servis_ve_json_kalicilik(self):
        with tempfile.TemporaryDirectory() as gecici_dizin:
            dosya = Path(gecici_dizin) / "siparisler.json"
            depo1 = SiparisDeposu(dosya)
            servis1 = SiparisServisi(depo1)
            kupon_yoneticisi = KuponYoneticisi()
            kupon_yoneticisi.kupon_tanimlama("HOSGELDIN10", 0.10, min_tutar=100.0)

            s1 = StandartSiparis("TST-15", "Nisanur Demir", self.ornek_urun, self.tarih)
            servis1.siparis_olustur(s1)
            sonuc = kupon_yoneticisi.indirim_uygula(s1, "HOSGELDIN10")
            servis1.siparis_onayla("TST-15")
            servis1.siparis_paketle("TST-15")

            depo2 = SiparisDeposu(dosya)
            yuklenen = depo2.id_ile_getir("TST-15")
            self.assertEqual(sonuc["yeni_tutar"], 900.0)
            self.assertEqual(yuklenen.durum, "paketlendi")

    # Taksitli sipariş tutarı, ödeme planı ve geçersiz taksit sayısını test eder.
    def test_taksitli_siparis(self):
        siparis = TaksitliSiparis("TST-16", "Kerem Arslan", self.ornek_urun, taksit_sayisi=6, banka_adi="İş Bankası", siparis_tarihi=self.tarih)
        self.assertEqual(siparis.tutar_hesapla(), 1070.0)
        self.assertEqual(len(siparis.odeme_plani_olustur()), 6)
        with self.assertRaises(ValueError):
            TaksitliSiparis("TST-17", "Kerem Arslan", self.ornek_urun, taksit_sayisi=5, siparis_tarihi=self.tarih)

    # İade talebi onaylandığında siparişin iptal olduğunu ve filtrelemeyi test eder.
    def test_iade_yoneticisi_ve_filtreleme(self):
        s1 = StandartSiparis("TST-18", "Nisanur Demir", self.ornek_urun, self.tarih)
        s2 = MagazadanTeslimSiparis("TST-19", "Fatma Şahin", self.ornek_urun, self.tarih, sube_kodu="SUBE-01")
        self.servis.siparis_olustur(s1)
        self.servis.siparis_olustur(s2)

        iade = IadeYoneticisi(self.depo)
        iade.iade_talebi_olustur("IADE-10", "TST-19", "Ürün beklentiyi karşılamadı")
        iade.iade_onayla("IADE-10")

        rapor = self.servis.gunluk_rapor_olustur(self.tarih)
        self.assertEqual(s2.durum, "iptal_edildi")
        self.assertEqual(rapor["toplam_gelir"], 1000.0)
        self.assertEqual(len(self.depo.musteriye_gore_filtrele("Nisanur")), 1)


if __name__ == "__main__":
    unittest.main()