from abc import ABC, abstractmethod
from typing import List, Optional, Dict
import unittest


class DepoUrunTaban(ABC):

    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
    ) -> None:
        if not urun_id:
            raise ValueError("Ürün ID boş olamaz.")
        if not stok_kodu:
            raise ValueError("Stok kodu boş olamaz.")
        if not ad:
            raise ValueError("Ürün adı boş olamaz.")
        if miktar < 0:
            raise ValueError("Miktar negatif olamaz.")
        if not konum:
            raise ValueError("Konum boş olamaz.")
        if durum not in ["in_stock", "low_stock", "out_of_stock"]:
            raise ValueError("Geçersiz stok durumu.")

        self._urun_id = urun_id
        self._stok_kodu = stok_kodu
        self._ad = ad
        self._miktar = miktar
        self._konum = konum
        self._durum = durum

    @property
    def urun_id(self) -> str:
        return self._urun_id

    @urun_id.setter
    def urun_id(self, deger: str) -> None:
        if not deger:
            raise ValueError("Ürün ID boş olamaz.")
        self._urun_id = deger

    @property
    def stok_kodu(self) -> str:
        return self._stok_kodu

    @stok_kodu.setter
    def stok_kodu(self, deger: str) -> None:
        if not deger:
            raise ValueError("Stok kodu boş olamaz.")
        self._stok_kodu = deger

    @property
    def ad(self) -> str:
        return self._ad

    @ad.setter
    def ad(self, deger: str) -> None:
        if not deger:
            raise ValueError("Ürün adı boş olamaz.")
        self._ad = deger

    @property
    def miktar(self) -> int:
        return self._miktar

    @miktar.setter
    def miktar(self, deger: int) -> None:
        if deger < 0:
            raise ValueError("Miktar negatif olamaz.")
        self._miktar = deger

    @property
    def konum(self) -> str:
        return self._konum

    @konum.setter
    def konum(self, deger: str) -> None:
        if not deger:
            raise ValueError("Konum boş olamaz.")
        self._konum = deger

    @property
    def durum(self) -> str:
        return self._durum

    @durum.setter
    def durum(self, deger: str) -> None:
        if deger not in ["in_stock", "low_stock", "out_of_stock"]:
            raise ValueError("Geçersiz stok durumu.")
        self._durum = deger

    @abstractmethod
    def urun_detaylarini_getir(self) -> str:
        pass

    @abstractmethod
    def depolama_maliyeti_hesapla(self) -> float:
        pass

    @abstractmethod
    def stok_durumunu_guncelle(self) -> None:
        pass

    @abstractmethod
    def veri_dogrula(self) -> bool:
        pass


class StandartUrun(DepoUrunTaban):

    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
        paketleme_turu: str = "Standart Kutu",
    ) -> None:
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        if not paketleme_turu:
            raise ValueError("Paketleme türü boş olamaz.")
        self._paketleme_turu = paketleme_turu

    @property
    def paketleme_turu(self) -> str:
        return self._paketleme_turu

    @paketleme_turu.setter
    def paketleme_turu(self, deger: str) -> None:
        if not deger:
            raise ValueError("Paketleme türü boş olamaz.")
        self._paketleme_turu = deger

    def urun_detaylarini_getir(self) -> str:
        return (
            f"Standart Ürün - ID: {self._urun_id}, Ad: {self._ad}, Paketleme:"
            f" {self._paketleme_turu}, Konum: {self._konum}"
        )

    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 10.0

    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 10:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    def veri_dogrula(self) -> bool:
        return bool(
            self._urun_id
            and self._stok_kodu
            and self._ad
            and self._miktar >= 0
            and self._konum
            and self._paketleme_turu
        )


class KirilabilirUrun(DepoUrunTaban):

    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
        koruma_seviyesi: str = "Yüksek",
    ) -> None:
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        if not koruma_seviyesi:
            raise ValueError("Koruma seviyesi boş olamaz.")
        self._koruma_seviyesi = koruma_seviyesi

    @property
    def koruma_seviyesi(self) -> str:
        return self._koruma_seviyesi

    @koruma_seviyesi.setter
    def koruma_seviyesi(self, deger: str) -> None:
        if not deger:
            raise ValueError("Koruma seviyesi boş olamaz.")
        self._koruma_seviyesi = deger

    def urun_detaylarini_getir(self) -> str:
        return (
            f"Kırılabilir Ürün - ID: {self._urun_id}, Ad: {self._ad}, Koruma:"
            f" {self._koruma_seviyesi}, Konum: {self._konum}"
        )

    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 25.0

    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 5:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    def veri_dogrula(self) -> bool:
        return bool(
            self._urun_id
            and self._stok_kodu
            and self._ad
            and self._miktar >= 0
            and self._konum
            and self._koruma_seviyesi
        )


class SogukZincirUrunu(DepoUrunTaban):

    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
        saklama_sicakligi: float = 4.0,
    ) -> None:
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        self._saklama_sicakligi = saklama_sicakligi

    @property
    def saklama_sicakligi(self) -> float:
        return self._saklama_sicakligi

    @saklama_sicakligi.setter
    def saklama_sicakligi(self, deger: float) -> None:
        self._saklama_sicakligi = deger

    def urun_detaylarini_getir(self) -> str:
        return (
            f"Soğuk Zincir Ürünü - ID: {self._urun_id}, Ad: {self._ad}, Sıcaklık:"
            f" {self._saklama_sicakligi}C, Konum: {self._konum}"
        )

    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 40.0

    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 8:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    def veri_dogrula(self) -> bool:
        return bool(
            self._urun_id and self._stok_kodu and self._ad and self._miktar >= 0 and self._konum
        )


class DepoRepository:

    def __init__(self) -> None:
        self._veri_tabani: Dict[str, DepoUrunTaban] = {}

    def kayit_ekle(self, urun: DepoUrunTaban) -> bool:
        if urun.urun_id in self._veri_tabani:
            return False
        self._veri_tabani[urun.urun_id] = urun
        return True

    def kayit_sil(self, urun_id: str) -> bool:
        if urun_id not in self._veri_tabani:
            return False
        del self._veri_tabani[urun_id]
        return True

    def id_ile_bul(self, urun_id: str) -> Optional[DepoUrunTaban]:
        return self._veri_tabani.get(urun_id)

    def tumunu_getir(self) -> List[DepoUrunTaban]:
        return list(self._veri_tabani.values())

    def duruma_gore_filtrele(self, durum: str) -> List[DepoUrunTaban]:
        return [u for u in self._veri_tabani.values() if u.durum == durum]

    def konuma_gore_filtrele(self, konum: str) -> List[DepoUrunTaban]:
        return [u for u in self._veri_tabani.values() if u.konum == konum]

    def kayit_sayisi(self) -> int:
        return len(self._veri_tabani)


class DepoServisi:

    def __init__(self, repository: DepoRepository) -> None:
        self._repository = repository

    def urun_ekle(self, urun: DepoUrunTaban) -> bool:
        if not urun.veri_dogrula():
            raise ValueError("Ürün verileri geçersiz, ekleme yapılamaz.")
        return self._repository.kayit_ekle(urun)

    def miktar_artir(self, urun_id: str, miktar: int) -> bool:
        if miktar <= 0:
            raise ValueError("Artırılacak miktar pozitif olmalıdır.")
        urun = self._repository.id_ile_bul(urun_id)
        if not urun:
            return False
        urun.miktar += miktar
        urun.stok_durumunu_guncelle()
        return True

    def miktar_azalt(self, urun_id: str, miktar: int) -> bool:
        if miktar <= 0:
            raise ValueError("Azaltılacak miktar pozitif olmalıdır.")
        urun = self._repository.id_ile_bul(urun_id)
        if not urun:
            return False
        if urun.miktar < miktar:
            raise ValueError("Depodaki miktardan fazla düşüş yapılamaz.")
        urun.miktar -= miktar
        urun.stok_durumunu_guncelle()
        return True

    def rafi_degistir(self, urun_id: str, yeni_konum: str) -> bool:
        if not yeni_konum:
            raise ValueError("Yeni konum boş olamaz.")
        urun = self._repository.id_ile_bul(urun_id)
        if not urun:
            return False
        urun.konum = yeni_konum
        return True

    def kritik_urunleri_listele(self) -> List[DepoUrunTaban]:
        return self._repository.duruma_gore_filtrele("low_stock")

    def sku_ile_ara(self, stok_kodu: str) -> Optional[DepoUrunTaban]:
        tum_urunler = self._repository.tumunu_getir()
        for urun in tum_urunler:
            if urun.stok_kodu == stok_kodu:
                return urun
        return None

    def depo_doluluk_raporu_uret(self) -> str:
        toplam_kayit = self._repository.kayit_sayisi()
        tum_urunler = self._repository.tumunu_getir()
        toplam_miktar = sum(urun.miktar for urun in tum_urunler)
        return (
            f"Depo Doluluk Raporu -> Toplam Ürün Çeşidi: {toplam_kayit} | Toplam"
            f" Ürün Miktarı: {toplam_miktar}"
        )

    def urun_sil(self, urun_id: str) -> bool:
        return self._repository.kayit_sil(urun_id)

    @classmethod
    def varsayilan_servis_olustur(cls) -> "DepoServisi":
        return cls(DepoRepository())

    @classmethod
    def sistem_bilgisi_ver(cls) -> str:
        return f"Servis Sınıfı: {cls.__name__} - Modül 1 Depo Yönetimi"

    @staticmethod
    def birim_fiyat_hesapla(temel_fiyat: float, katsayi: float) -> float:
        if temel_fiyat < 0 or katsayi < 0:
            raise ValueError("Değerler negatif olamaz.")
        return temel_fiyat * katsayi

    @staticmethod
    def barkod_gecerli_mi(barkod: str) -> bool:
        return bool(barkod and len(barkod) >= 5)


class TestDepoModuluGenis(unittest.TestCase):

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

    def test_standart_urun_olusturma_ve_ozellikler(self) -> None:
        self.assertEqual(self.urun_standart.urun_id, "U101")
        self.assertEqual(self.urun_standart.stok_kodu, "SKU-STD-1")
        self.assertEqual(self.urun_standart.ad, "Genel Koli")
        self.assertEqual(self.urun_standart.miktar, 50)
        self.assertEqual(self.urun_standart.konum, "Raf-A1")
        self.assertEqual(self.urun_standart.durum, "in_stock")
        self.assertEqual(self.urun_standart.paketleme_turu, "Karton Kutu")

    def test_kirilabilir_urun_detay_ve_maliyet(self) -> None:
        self.assertEqual(self.urun_kirilabilir.koruma_seviyesi, "Çok Yüksek")
        self.assertIn(
            "Kırılabilir Ürün", self.urun_kirilabilir.urun_detaylarini_getir()
        )
        self.assertEqual(self.urun_kirilabilir.depolama_maliyeti_hesapla(), 300.0)

    def test_soguk_zincir_urun_sicaklik_ve_maliyet(self) -> None:
        self.assertEqual(self.urun_soguk.saklama_sicakligi, -20.0)
        self.assertIn(
            "Soğuk Zincir Ürünü", self.urun_soguk.urun_detaylarini_getir()
        )
        self.assertEqual(self.urun_soguk.depolama_maliyeti_hesapla(), 1000.0)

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

    def test_repository_ekleme_ve_tekrar_ekleme_kontrolu(self) -> None:
        sonuc1 = self.repository.kayit_ekle(self.urun_standart)
        self.assertTrue(sonuc1)
        sonuc2 = self.repository.kayit_ekle(self.urun_standart)
        self.assertFalse(sonuc2)
        self.assertEqual(self.repository.kayit_sayisi(), 1)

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

    def test_repository_kayit_silme(self) -> None:
        self.repository.kayit_ekle(self.urun_standart)
        silindi = self.repository.kayit_sil("U101")
        self.assertTrue(silindi)
        self.assertIsNone(self.repository.id_ile_bul("U101"))
        silinmedi = self.repository.kayit_sil("OLMAYAN_ID")
        self.assertFalse(silinmedi)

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

    def test_repository_tum_kayitlari_getir_kontrolu(self) -> None:
        u1 = StandartUrun("T-1", "SKU-T1", "Ürün 1", 10, "Raf-1")
        u2 = StandartUrun("T-2", "SKU-T2", "Ürün 2", 20, "Raf-2")
        self.repository.kayit_ekle(u1)
        self.repository.kayit_ekle(u2)
        liste = self.repository.tumunu_getir()
        self.assertEqual(len(liste), 2)
        self.assertIn(u1, liste)
        self.assertIn(u2, liste)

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


def calistir_tam_sistem_demosu() -> None:
    print("=" * 60)
    print(" DEPO YÖNETİM SİSTEMİ MODÜL 1 - KAPSAMLI DEMO BAŞLATILIYOR ")
    print("=" * 60)

    repo = DepoRepository()
    servis = DepoServisi(repo)

    print("\n[Aşama 1] Çeşitli ürün nesneleri oluşturuluyor ve ekleniyor...")
    u1 = StandartUrun(
        urun_id="DMS-001",
        stok_kodu="SKU-DEMO-ST1",
        ad="Ofis Sandalyesi",
        miktar=40,
        konum="Depo-A-Raf1",
        paketleme_turu="Güçlendirilmiş Koli",
    )
    u2 = KirilabilirUrun(
        urun_id="DMS-002",
        stok_kodu="SKU-DEMO-FR2",
        ad="Kristal Avize",
        miktar=6,
        konum="Depo-B-Raf4",
        koruma_seviyesi="Maksimum Hassasiyet",
    )
    u3 = SogukZincirUrunu(
        urun_id="DMS-003",
        stok_kodu="SKU-DEMO-CL3",
        ad="Biyolojik Aşı Serumu",
        miktar=15,
        konum="Depo-C-SogukHava",
        saklama_sicakligi=-25.0,
    )

    servis.urun_ekle(u1)
    servis.urun_ekle(u2)
    servis.urun_ekle(u3)
    print(f"-> Başarıyla eklenen toplam ürün çeşidi: {repo.kayit_sayisi()}")

    print("\n[Aşama 2] Ürün detayları ve depolama maliyetleri listeleniyor...")
    for urun in repo.tumunu_getir():
        print(
            f" * {urun.urun_detaylarini_getir()} | Maliyet:"
            f" {urun.depolama_maliyeti_hesapla()} TL"
        )

    print("\n[Aşama 3] Miktar artırma ve azaltma operasyonları gerçekleştiriliyor...")
    servis.miktar_artir("DMS-001", 15)
    print(f"-> Ofis Sandalyesi yeni miktar: {u1.miktar}")

    servis.miktar_azalt("DMS-002", 3)
    u2.stok_durumunu_guncelle()
    print(f"-> Kristal Avize yeni miktar: {u2.miktar} | Durum: {u2.durum}")