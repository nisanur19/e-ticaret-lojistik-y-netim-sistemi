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
    IadeYoneticisi
)
class TestModul2(unittest.TestCase):
    def setUp(self):
        self.ornek_urun = [{"ad": "Test Ürünü", "fiyat": 1000.0, "adet": 1}]
        self.depo = SiparisDeposu()
        self.servis = SiparisServisi(self.depo)
    def test_standart_siparis(self):
        s1 = StandartSiparis("TST-01", "Nisanur Demir", self.ornek_urun)
        s2 = StandartSiparis("TST-02", "Nisanur Demir", [{"ad": "Kablo", "fiyat": 200.0, "adet": 1}])
        self.assertEqual(s1.toplam_tutar, 1000.0)
        self.assertEqual(s2.toplam_tutar, 239.90)
    def test_ekspres_siparis(self):
        s1 = EkspresSiparis("TST-03", "Beyza Bolat", self.ornek_urun, ayni_gun_teslimat=False)
        s2 = EkspresSiparis("TST-04", "Beyza Bolat", self.ornek_urun, ayni_gun_teslimat=True)
        self.assertEqual(s1.toplam_tutar, 1079.90)
        self.assertEqual(s2.toplam_tutar, 1129.90)
    def test_kurumsal_siparis(self):
        siparis = KurumsalSiparis("TST-05", "Deniz Aktaş", self.ornek_urun, "1234567890")
        self.assertEqual(siparis.toplam_tutar, 880.0)
        with self.assertRaises(ValueError):
            KurumsalSiparis("TST-06", "Hatalı Firma", self.ornek_urun, "123")
    def test_hediyelik_siparis(self):
        siparis = HediyelikSiparis("TST-07", "Ayşe Kaya", self.ornek_urun, "Mutlu yıllar!")
        self.assertEqual(siparis.toplam_tutar, 1029.90)
        with self.assertRaises(ValueError):
            HediyelikSiparis("TST-08", "Ayşe Kaya", self.ornek_urun, "x" * 201)
    def test_magazadan_teslim_siparis(self):
        siparis = MagazadanTeslimSiparis("TST-09", "Fatma Şahin", self.ornek_urun, "IST01")
        self.assertEqual(siparis.toplam_tutar, 1000.0)
        with self.assertRaises(ValueError):
            MagazadanTeslimSiparis("TST-10", "Fatma Şahin", self.ornek_urun, "A1")
    def test_kapida_odeme(self):
        siparis = KapidaOdeme(
            "TST-11",
            "Ada Korkmaz",
            self.ornek_urun,
            odeme_tercihi="kart",
            teslimat_adresi="Atatürk Bulvarı No:45 Çankaya",
        )
        self.assertEqual(siparis.toplam_tutar, 1027.0)
        self.assertTrue(siparis.tahsilati_onayla(1027.0))
        with self.assertRaises(ValueError):
            KapidaOdeme(
                "TST-12",
                "Limit Üstü",
                [{"ad": "Pahalı", "fiyat": 7000.0, "adet": 1}],
                odeme_tercihi="nakit",
                teslimat_adresi="Atatürk Bulvarı No:45 Çankaya",
            )
    def test_abonelik_siparisi(self):
        abonelik = AbonelikSiparisi("TST-13", "Selin Kaya", self.ornek_urun, periyot="yillik", donem_sayisi=1)
        self.assertEqual(abonelik.toplam_tutar, 800.0)
        self.assertTrue(abonelik.aboneligi_dondur())
        self.assertFalse(abonelik.abonelik_aktif)
    def test_on_siparis(self):
        siparis_tarihi = datetime(2026, 12, 1)
        cikis_tarihi = siparis_tarihi + timedelta(days=45)
        on_siparis = OnSiparis(
            "TST-14",
            "Ece Yıldız",
            self.ornek_urun,
            cikis_tarihi=cikis_tarihi,
            kapora_orani=0.30,
            siparis_tarihi=siparis_tarihi,
        )
        self.assertEqual(on_siparis.toplam_tutar, 920.0)
        self.assertEqual(on_siparis.kapora_tutari_hesapla(), 276.0)
        self.assertEqual(on_siparis.kalan_bakiye_hesapla(), 644.0)
    def test_servis_ve_json_kalicilik(self):
        with tempfile.TemporaryDirectory() as gecici_dizin:
            dosya = Path(gecici_dizin) / "siparisler.json"
            depo1 = SiparisDeposu(dosya)
            servis1 = SiparisServisi(depo1)
            s1 = StandartSiparis("TST-15", "Nisanur Demir", self.ornek_urun)
            servis1.siparis_olustur(s1)
            servis1.siparise_kupon_uygula("TST-15", "HOSGELDIN10")
            servis1.durum_guncelle("TST-15", "kargoda")
            depo2 = SiparisDeposu(dosya)
            yuklenen = depo2.getir("TST-15")
            self.assertEqual(yuklenen.toplam_tutar, 900.0)
            self.assertEqual(yuklenen.durum, "kargoda")
    def test_taksitli_siparis(self):
        siparis = TaksitliSiparis("TST-16", "Kerem Arslan", self.ornek_urun, taksit_sayisi=6, banka_adi="İş Bankası")
        self.assertEqual(siparis.toplam_tutar, 1070.0)
        self.assertEqual(len(siparis.odeme_plani_olustur()), 6)
        with self.assertRaises(ValueError):
            TaksitliSiparis("TST-17", "Kerem Arslan", self.ornek_urun, taksit_sayisi=5)
    def test_iade_yoneticisi_ve_filtreleme(self):
        s1 = StandartSiparis("TST-18", "Nisanur Demir", self.ornek_urun)
        s2 = MagazadanTeslimSiparis("TST-19", "Fatma Şahin", self.ornek_urun, "IST01")
        self.servis.siparis_olustur(s1)
        self.servis.siparis_olustur(s2)
        iade = IadeYoneticisi(self.depo)
        iade.iade_talebi_olustur("IADE-10", "TST-19", "Ürün beklentiyi karşılamadı")
        iade.iade_onayla("IADE-10")

        self.assertEqual(s2.durum, "iptal_edildi")
        self.assertEqual(self.servis.toplam_ciro_hesapla(), 1000.0)
        self.assertEqual(len(self.depo.musteriye_gore_filtrele("Nisanur")), 1)
if __name__ == "__main__":
    unittest.main()