import unittest

from app.modules.module_1.base import DepoUrunTaban
from app.modules.module_1.implementations import (
    KirilabilirUrun,
    SogukZincirUrunu,
    StandartUrun,
)
from app.modules.module_1.repository import DepoRepository
from app.modules.module_1.servis import DepoServisi


# Depo modülündeki ürün, repository ve servis davranışlarını doğrulayan birim test sınıfı
class TestDepoModuluGenis(unittest.TestCase):
    # Her test öncesinde repository, servis ve örnek ürün nesnelerini hazırlar
    def setUp(self) -> None:
        self.repository = DepoRepository()
        self.servis = DepoServisi(self.repository)
        self.urun_standart = StandartUrun(
            urun_id="U101",
            stok_kodu="SKU-STD-1",
            ad="Genel Koli",
            miktar=50,
            konum="Raf-A1",
            paketleme_turu="Karton Kutu",
        )
        self.urun_kirilabilir = KirilabilirUrun(
            urun_id="U102",
            stok_kodu="SKU-FRG-2",
            ad="Cam Bardak Takımı",
            miktar=12,
            konum="Raf-B2",
            koruma_seviyesi="Çok Yüksek",
        )
        self.urun_soguk = SogukZincirUrunu(
            urun_id="U103",
            stok_kodu="SKU-CLD-3",
            ad="Aşı Kutusu",
            miktar=25,
            konum="Raf-C3",
            saklama_sicakligi=-20.0,
        )

    # Standart ürünün başlangıç alanlarını ve özellik değerlerini test eder
    def test_standart_urun_olusturma_ve_ozellikler(self) -> None:
        self.assertEqual(self.urun_standart.urun_id, "U101")
        self.assertEqual(self.urun_standart.stok_kodu, "SKU-STD-1")
        self.assertEqual(self.urun_standart.ad, "Genel Koli")
        self.assertEqual(self.urun_standart.miktar, 50)
        self.assertEqual(self.urun_standart.konum, "Raf-A1")
        self.assertEqual(self.urun_standart.durum, "in_stock")
        self.assertEqual(self.urun_standart.paketleme_turu, "Karton Kutu")

    # Kırılabilir ürünün koruma seviyesi, detay metni ve depolama maliyetini test eder
    def test_kirilabilir_urun_detay_ve_maliyet(self) -> None:
        self.assertEqual(self.urun_kirilabilir.koruma_seviyesi, "Çok Yüksek")
        self.assertIn(
            "Kırılabilir Ürün", self.urun_kirilabilir.urun_detaylarini_getir()
        )
        self.assertEqual(
            self.urun_kirilabilir.depolama_maliyeti_hesapla(), 150.0
        )

    # Soğuk zincir ürününün saklama sıcaklığı, detay metni ve depolama maliyetini test eder
    def test_soguk_zincir_urun_sicaklik_ve_maliyet(self) -> None:
        self.assertEqual(self.urun_soguk.saklama_sicakligi, -20.0)
        self.assertIn(
            "Soğuk Zincir Ürünü", self.urun_soguk.urun_detaylarini_getir()
        )
        self.assertEqual(self.urun_soguk.depolama_maliyeti_hesapla(), 500.0)

    # Negatif miktar ve geçersiz alan atamalarında ValueError fırlatıldığını test eder
    def test_negatif_miktar_ve_gecersiz_deger_hatalari(self) -> None:
        with self.assertRaises(ValueError):
            self.urun_standart.miktar = -10
        with self.assertRaises(ValueError):
            self.urun_standart.urun_id = ""
        with self.assertRaises(ValueError):
            self.urun_standart.stok_kodu = ""
        with self.assertRaises(ValueError):
            self.urun_standart.konum = ""
        with self.assertRaises(ValueError):
            self.urun_standart.durum = "gecersiz_durum"

    # Farklı stok miktar eşiklerinde durumun doğru güncellendiğini test eder
    def test_stok_durumu_otomatik_guncelleme_esikleri(self) -> None:
        self.urun_standart.miktar = 5
        self.urun_standart.stok_durumunu_guncelle()
        self.assertEqual(self.urun_standart.durum, "low_stock")

        self.urun_standart.miktar = 0
        self.urun_standart.stok_durumunu_guncelle()
        self.assertEqual(self.urun_standart.durum, "out_of_stock")

        self.urun_standart.miktar = 100
        self.urun_standart.stok_durumunu_guncelle()
        self.assertEqual(self.urun_standart.durum, "in_stock")

    # Repository kayıt ekleme ve aynı ID ile tekrar ekleme engellemesini test eder
    def test_repository_ekleme_ve_tekrar_ekleme_kontrolu(self) -> None:
        sonuc1 = self.repository.kayit_ekle(self.urun_standart)
        self.assertTrue(sonuc1)
        sonuc2 = self.repository.kayit_ekle(self.urun_standart)
        self.assertFalse(sonuc2)
        self.assertEqual(self.repository.kayit_sayisi(), 1)

    # Repository ID arama, durum/konum filtreleme ve tüm kayıtları getirme metotlarını test eder
    def test_repository_id_ve_filtreleme_metotlari(self) -> None:
        self.repository.kayit_ekle(self.urun_standart)
        self.repository.kayit_ekle(self.urun_kirilabilir)

        bulunan = self.repository.id_ile_bul("U101")
        self.assertEqual(bulunan, self.urun_standart)
        self.assertIsNone(self.repository.id_ile_bul("OLMAYAN_ID"))

        self.urun_standart.durum = "low_stock"
        kritikler = self.repository.duruma_gore_filtrele("low_stock")
        self.assertEqual(len(kritikler), 1)

        konumdakiler = self.repository.konuma_gore_filtrele("Raf-B2")
        self.assertEqual(len(konumdakiler), 1)

        tum_kayitlar = self.repository.tumunu_getir()
        self.assertEqual(len(tum_kayitlar), 2)

    # Repository üzerinden kayıt silme ve var olmayan kayıt silme davranışını test eder
    def test_repository_kayit_silme(self) -> None:
        self.repository.kayit_ekle(self.urun_standart)
        silindi = self.repository.kayit_sil("U101")
        self.assertTrue(silindi)
        self.assertIsNone(self.repository.id_ile_bul("U101"))
        silinmedi = self.repository.kayit_sil("OLMAYAN_ID")
        self.assertFalse(silinmedi)

    # Servis üzerinden miktar artırma, azaltma ve hatalı/olmayan kayıt durumlarını test eder
    def test_servis_miktar_artir_azalt_islemleri(self) -> None:
        self.servis.urun_ekle(self.urun_standart)

        self.assertTrue(self.servis.miktar_artir("U101", 20))
        self.assertEqual(self.urun_standart.miktar, 70)

        self.assertTrue(self.servis.miktar_azalt("U101", 30))
        self.assertEqual(self.urun_standart.miktar, 40)

        with self.assertRaises(ValueError):
            self.servis.miktar_artir("U101", 0)
        with self.assertRaises(ValueError):
            self.servis.miktar_azalt("U101", -5)
        with self.assertRaises(ValueError):
            self.servis.miktar_azalt("U101", 9999)

        self.assertFalse(self.servis.miktar_artir("OLMAYAN", 10))
        self.assertFalse(self.servis.miktar_azalt("OLMAYAN", 10))

    # Servis üzerinden raf değiştirme ve SKU koduna göre arama işlemlerini test eder
    def test_servis_raf_degistirme_ve_arama(self) -> None:
        self.servis.urun_ekle(self.urun_standart)

        self.assertTrue(self.servis.rafi_degistir("U101", "Raf-Z9"))
        self.assertEqual(self.urun_standart.konum, "Raf-Z9")

        with self.assertRaises(ValueError):
            self.servis.rafi_degistir("U101", "")
        self.assertFalse(self.servis.rafi_degistir("OLMAYAN", "Raf-Z9"))

        bulunan_sku = self.servis.sku_ile_ara("SKU-STD-1")
        self.assertEqual(bulunan_sku, self.urun_standart)
        self.assertIsNone(self.servis.sku_ile_ara("OLMAYAN_SKU"))

    # Doluluk raporu, sınıf metotları ve statik metotları test eder
    def test_servis_rapor_ve_sinif_metotlari(self) -> None:
        self.servis.urun_ekle(self.urun_standart)
        self.servis.urun_ekle(self.urun_kirilabilir)

        rapor = self.servis.depo_doluluk_raporu_uret()
        self.assertIn("Toplam Ürün Çeşidi: 2", rapor)

        fiyat = DepoServisi.birim_fiyat_hesapla(100.0, 1.5)
        self.assertEqual(fiyat, 150.0)

        with self.assertRaises(ValueError):
            DepoServisi.birim_fiyat_hesapla(-10.0, 1.0)

        self.assertTrue(DepoServisi.barkod_gecerli_mi("ABC12345"))
        self.assertFalse(DepoServisi.barkod_gecerli_mi("123"))

        self.assertIn("Depo Yönetimi", DepoServisi.sistem_bilgisi_ver())

        yeni_servis_ornegi = DepoServisi.varsayilan_servis_olustur()
        self.assertIsInstance(yeni_servis_ornegi, DepoServisi)

    # Birden fazla ürün ekleme ve stok bitiş durumu güncelleme senaryosunu test eder
    def test_coklu_urun_ve_depo_akisi_senaryosu(self) -> None:
        u_ekstra_1 = StandartUrun(
            urun_id="EK-01",
            stok_kodu="SKU-EK-1",
            ad="Ekstra Koli A",
            miktar=10,
            konum="Raf-Z1",
        )
        u_ekstra_2 = StandartUrun(
            urun_id="EK-02",
            stok_kodu="SKU-EK-2",
            ad="Ekstra Koli B",
            miktar=0,
            konum="Raf-Z2",
        )
        self.servis.urun_ekle(u_ekstra_1)
        self.servis.urun_ekle(u_ekstra_2)
        u_ekstra_2.stok_durumunu_guncelle()
        self.assertEqual(u_ekstra_2.durum, "out_of_stock")
        self.assertEqual(self.repository.kayit_sayisi(), 2)

    # Repository tumunu_getir metodunun eklenen tüm kayıtları içerdiğini test eder
    def test_repository_tum_kayitlari_getir_kontrolu(self) -> None:
        u1 = StandartUrun("T-1", "SKU-T1", "Ürün 1", 10, "Raf-1")
        u2 = StandartUrun("T-2", "SKU-T2", "Ürün 2", 20, "Raf-2")
        self.repository.kayit_ekle(u1)
        self.repository.kayit_ekle(u2)
        liste = self.repository.tumunu_getir()
        self.assertEqual(len(liste), 2)
        self.assertIn(u1, liste)
        self.assertIn(u2, liste)

    # Geçersiz parametre ve boş zorunlu alanlarda hata fırlatıldığını test eder
    def test_servis_gecersiz_islem_ve_parametreler(self) -> None:
        with self.assertRaises(ValueError):
            self.servis.miktar_artir("", 10)
        with self.assertRaises(ValueError):
            self.servis.miktar_azalt("", 5)
        with self.assertRaises(ValueError):
            StandartUrun("", "SKU", "Ad", 10, "Konum")
        with self.assertRaises(ValueError):
            StandartUrun("ID", "", "Ad", 10, "Konum")
        with self.assertRaises(ValueError):
            StandartUrun("ID", "SKU", "Ad", 10, "")


if __name__ == "__main__":
    unittest.main()