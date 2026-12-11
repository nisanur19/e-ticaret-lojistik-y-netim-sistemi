from typing import List, Optional
from app.modules.module_1.base import DepoUrunTaban
from app.modules.module_1.repository import DepoRepository


# Depo stok ve raf işlemlerini yöneten servis sınıfı
class DepoServisi:

    # Depo servisini ilgili repository nesnesiyle başlatır
    def __init__(self, repository: DepoRepository) -> None:
        self._repository = repository

    # Doğrulanan ürünü depoya ekler
    def urun_ekle(self, urun: DepoUrunTaban) -> bool:
        if not urun.veri_dogrula():
            raise ValueError("Ürün verileri geçersiz, ekleme yapılamaz.")
        return self._repository.kayit_ekle(urun)

    # Belirtilen ürünün stok miktarını artırır ve durumunu günceller
    def miktar_artir(self, urun_id: str, miktar: int) -> bool:
        if miktar <= 0:
            raise ValueError("Artırılacak miktar pozitif olmalıdır.")
        urun = self._repository.id_ile_bul(urun_id)
        if not urun:
            return False
        urun.miktar += miktar
        urun.stok_durumunu_guncelle()
        return True

    # Belirtilen ürünün stok miktarını azaltır ve durumunu günceller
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

    # Ürünün raf konumunu günceller
    def rafi_degistir(self, urun_id: str, yeni_konum: str) -> bool:
        if not yeni_konum:
            raise ValueError("Yeni konum boş olamaz.")
        urun = self._repository.id_ile_bul(urun_id)
        if not urun:
            return False
        urun.konum = yeni_konum
        return True

    # Düşük stok durumundaki ürünleri listeler
    def kritik_urunleri_listele(self) -> List[DepoUrunTaban]:
        return self._repository.duruma_gore_filtrele("low_stock")

    # Stok koduna göre eşleşen ürünü arar
    def sku_ile_ara(self, stok_kodu: str) -> Optional[DepoUrunTaban]:
        tum_urunler = self._repository.tumunu_getir()
        for urun in tum_urunler:
            if urun.stok_kodu == stok_kodu:
                return urun
        return None

    # Depodaki toplam ürün çeşidi ve miktarını içeren özet raporu üretir
    def depo_doluluk_raporu_uret(self) -> str:
        toplam_kayit = self._repository.kayit_sayisi()
        tum_urunler = self._repository.tumunu_getir()
        toplam_miktar = sum(urun.miktar for urun in tum_urunler)
        return (
            f"Depo Doluluk Raporu -> Toplam Ürün Çeşidi: {toplam_kayit} | Toplam"
            f" Ürün Miktarı: {toplam_miktar}"
        )

    # Belirtilen ID'ye sahip ürünü depodan siler
    def urun_sil(self, urun_id: str) -> bool:
        return self._repository.kayit_sil(urun_id)

    # Varsayılan repository ile yeni bir DepoServisi örneği oluşturur
    @classmethod
    def varsayilan_servis_olustur(cls) -> "DepoServisi":
        return cls(DepoRepository())

    # Servis sınıfına ait sistem bilgisini döndürür
    @classmethod
    def sistem_bilgisi_ver(cls) -> str:
        return f"Servis Sınıfı: {cls.__name__} - Modül 1 Depo Yönetimi"

    # Temel fiyat ve katsayıya göre birim fiyatı hesaplar
    @staticmethod
    def birim_fiyat_hesapla(temel_fiyat: float, katsayi: float) -> float:
        if temel_fiyat < 0 or katsayi < 0:
            raise ValueError("Değerler negatif olamaz.")
        return temel_fiyat * katsayi

    # Barkodun geçerli uzunlukta olup olmadığını kontrol eder
    @staticmethod
    def barkod_gecerli_mi(barkod: str) -> bool:
        return bool(barkod and len(barkod) >= 5)

    # Parsel kayıtlarını bellekte tutan ve sorgulayan depo sınıfı
    class ParselRepository:

     # Parsel listesini başlatır
     def __init__(self):
        self.__parseller = []

    # Yeni parseli doğrular ve listeye ekler
    def ekle(self, parsel):
        if parsel is None:
            raise ValueError("Eklenecek parsel bos olamaz.")

        if self.id_ile_bul(parsel.parsel_id) is not None:
            raise ValueError("Bu ID ile kayitli bir parsel zaten mevcut.")

        self.__parseller.append(parsel)
        return parsel

    # ID'ye göre parseli listeden siler ve döndürür
    def sil(self, parsel_id):
        if not isinstance(parsel_id, int) or isinstance(parsel_id, bool) or parsel_id <= 0:
            raise ValueError("Parsel ID pozitif bir tam sayi olmalidir.")

        for indeks, parsel in enumerate(self.__parseller):
            if parsel.parsel_id == parsel_id:
                return self.__parseller.pop(indeks)

        raise ValueError("Silinecek parsel bulunamadi.")

    # Mevcut parsel kaydını günceller
    def guncelle(self, guncel_parsel):
        if guncel_parsel is None:
            raise ValueError("Guncellenecek parsel bos olamaz.")

        for indeks, parsel in enumerate(self.__parseller):
            if parsel.parsel_id == guncel_parsel.parsel_id:
                self.__parseller[indeks] = guncel_parsel
                return guncel_parsel

        raise ValueError("Guncellenecek parsel bulunamadi.")

    # ID'ye göre parsel nesnesini bulur
    def id_ile_bul(self, parsel_id):
        if not isinstance(parsel_id, int) or isinstance(parsel_id, bool) or parsel_id <= 0:
            return None

        for parsel in self.__parseller:
            if parsel.parsel_id == parsel_id:
                return parsel

        return None

    # Ada göre büyük/küçük harf duyarsız parsel arar
    def ada_gore_bul(self, ad):
        if not isinstance(ad, str) or not ad.strip():
            raise ValueError("Aranacak parsel adi metin olmalidir.")

        aranan = ad.strip().lower()
        for parsel in self.__parseller:
            if parsel.ad.lower() == aranan:
                return parsel

        return None

    # Tüm parsellerin kopya listesini döndürür
    def tumunu_getir(self):
        return list(self.__parseller)

    # Kayıtlı parsel sayısını döndürür
    def sayac_getir(self):
        return len(self.__parseller)

    # Parsel listesinin boş olup olmadığını kontrol eder
    def bos_mu(self):
        return len(self.__parseller) == 0

    # Durum bilgisine göre parselleri filtreler
    def duruma_gore_filtrele(self, durum):
        if not isinstance(durum, str) or not durum.strip():
            raise ValueError("Durum bilgisi metin olmalidir.")

        aranan = durum.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.durum == aranan:
                sonuc.append(parsel)

        return sonuc

    # Toprak tipine göre parselleri filtreler
    def toprak_turune_gore_filtrele(self, toprak_tipi):
        if not isinstance(toprak_tipi, str) or not toprak_tipi.strip():
            raise ValueError("Toprak tipi metin olmalidir.")

        aranan = toprak_tipi.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.toprak_tipi.lower() == aranan:
                sonuc.append(parsel)

        return sonuc

    # Parsel tipine göre parselleri filtreler
    def parsel_tipine_gore_filtrele(self, parsel_tipi):
        if not isinstance(parsel_tipi, str) or not parsel_tipi.strip():
            raise ValueError("Parsel tipi metin olmalidir.")

        aranan = parsel_tipi.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.parsel_tipini_getir().lower() == aranan:
                sonuc.append(parsel)

        return sonuc

    # Parseldeki ürün adına göre filtreleme yapar
    def urune_gore_filtrele(self, urun_adi):
        if not isinstance(urun_adi, str) or not urun_adi.strip():
            raise ValueError("Urun adi metin olmalidir.")

        aranan = urun_adi.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.urun_adi is not None and parsel.urun_adi.lower() == aranan:
                sonuc.append(parsel)

        return sonuc

    # Minimum ve maksimum dekar aralığına göre parselleri filtreler
    def alan_araligina_gore_filtrele(self, min_alan, max_alan):
        if not isinstance(min_alan, (int, float)) or isinstance(min_alan, bool):
            raise ValueError("Minimum alan sayisal olmalidir.")

        if not isinstance(max_alan, (int, float)) or isinstance(max_alan, bool):
            raise ValueError("Maksimum alan sayisal olmalidir.")

        if min_alan < 0 or max_alan < min_alan:
            raise ValueError("Gecersiz alan araligi.")

        sonuc = []
        for parsel in self.__parseller:
            if min_alan <= parsel.alan_dekar <= max_alan:
                sonuc.append(parsel)

        return sonuc

    # Belirtilen ID'ye sahip parselin var olup olmadığını döndürür
    def var_mi(self, parsel_id):
        return self.id_ile_bul(parsel_id) is not None

    # Tüm parsel kayıtlarını temizler
    def temizle(self):
        self.__parseller.clear()
        return True
    from typing import List, Optional
from app.modules.module_1.base import DepoUrunTaban
from app.modules.module_1.repository import DepoRepository


# Tehlikeli madde içeren depo ürünlerini temsil eden sınıf
class TehlikeliMaddeUrun(DepoUrunTaban):

    # Tehlikeli madde ürününü ve tehlike sınıfını başlatır
    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        tehlike_sinifi: str,
        durum: str = "in_stock",
    ):
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        self._tehlike_sinifi = tehlike_sinifi

    # Tehlike sınıfını döndürür
    @property
    def tehlike_sinifi(self) -> str:
        return self._tehlike_sinifi

    # Tehlike sınıfını doğrular ve günceller
    @tehlike_sinifi.setter
    def tehlike_sinifi(self, deger: str) -> None:
        if not deger:
            raise ValueError("Tehlike sınıfı boş bırakılamaz.")
        self._tehlike_sinifi = deger

    # Tehlikeli maddenin sınıf ve konum detayını metin olarak döndürür
    def urun_detaylarini_getir(self) -> str:
        return (
            f"Tehlikeli Madde - Sınıf: {self._tehlike_sinifi}, Konum:"
            f" {self._konum}"
        )

    # Tehlikeli madde için toplam depolama maliyetini hesaplar
    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 35.0

    # Stok miktarına göre tehlikeli maddenin durumunu günceller
    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 8:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    # Zorunlu alanların ve tehlike sınıfının dolu olduğunu doğrular
    def veri_dogrula(self) -> bool:
        return bool(
            self._urun_id
            and self._stok_kodu
            and self._miktar >= 0
            and self._tehlike_sinifi
        )


# Özelleştirilebilir düşük stok eşiği sunan gelişmiş depo servisi sınıfı
class DepoServisiGelistirilmis:

    # Geliştirilmiş servisi repository ve düşük stok eşiği ile başlatır
    def __init__(
        self, repository: DepoRepository, dusuk_stok_esigi: int = 10
    ) -> None:
        self._repository = repository
        self._dusuk_stok_esigi = dusuk_stok_esigi

    # Ürünü doğrular, durumunu günceller ve depoya ekler
    def urun_ekle(self, urun: DepoUrunTaban) -> bool:
        if not urun.veri_dogrula():
            raise ValueError("Ürün verileri geçersiz.")
        self._otomatik_durum_kontrolu(urun)
        return self._repository.kayit_ekle(urun)

    # Ürün miktarını yeni değere günceller ve stok durumunu denetler
    def miktar_guncelle_otomatik(self, urun_id: str, yeni_miktar: int) -> bool:
        if yeni_miktar < 0:
            raise ValueError("Negatif miktar girişi reddedildi.")
        urun = self._repository.id_ile_bul(urun_id)
        if not urun:
            return False
        urun.miktar = yeni_miktar
        self._otomatik_durum_kontrolu(urun)
        return True

    # Ürün miktarına göre stok durumunu otomatik olarak ayarlar
    def _otomatik_durum_kontrolu(self, urun: DepoUrunTaban) -> None:
        if urun.miktar <= 0:
            urun.durum = "out_of_stock"
        elif urun.miktar < self._dusuk_stok_esigi:
            urun.durum = "low_stock"
        else:
            urun.durum = "in_stock"