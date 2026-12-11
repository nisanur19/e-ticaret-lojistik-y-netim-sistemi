from abc import ABC, abstractmethod


# Depo ürünlerindeki ortak özellikleri ve soyut davranışları tanımlayan temel sınıf
class DepoUrunTaban(ABC):
    # Temel ürün bilgilerini ve stok durumunu başlatır
    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
    ):
        self._urun_id = urun_id
        self._stok_kodu = stok_kodu
        self._ad = ad
        self._miktar = miktar
        self._konum = konum
        self._durum = durum

    # Ürün ID değerini döndürür
    @property
    def urun_id(self) -> str:
        return self._urun_id

    # Ürün ID değerini doğrular ve günceller
    @urun_id.setter
    def urun_id(self, deger: str) -> None:
        if not deger:
            raise ValueError("Ürün ID alanı boş bırakılamaz.")
        self._urun_id = deger

    # Stok kodu değerini döndürür
    @property
    def stok_kodu(self) -> str:
        return self._stok_kodu

    # Stok kodu değerini doğrular ve günceller
    @stok_kodu.setter
    def stok_kodu(self, deger: str) -> None:
        if not deger:
            raise ValueError("Stok kodu boş bırakılamaz.")
        self._stok_kodu = deger

    # Ürün adını döndürür
    @property
    def ad(self) -> str:
        return self._ad

    # Ürün adını doğrular ve günceller
    @ad.setter
    def ad(self, deger: str) -> None:
        if not deger:
            raise ValueError("Ürün adı boş bırakılamaz.")
        self._ad = deger

    # Ürün miktarını döndürür
    @property
    def miktar(self) -> int:
        return self._miktar

    # Ürün miktarını doğrular ve günceller
    @miktar.setter
    def miktar(self, deger: int) -> None:
        if deger < 0:
            raise ValueError("Ürün miktarı negatif olamaz.")
        self._miktar = deger

    # Raf konumunu döndürür
    @property
    def konum(self) -> str:
        return self._konum

    # Raf konumunu doğrular ve günceller
    @konum.setter
    def konum(self, deger: str) -> None:
        if not deger:
            raise ValueError("Raf konumu boş bırakılamaz.")
        self._konum = deger

    # Stok durumunu döndürür
    @property
    def durum(self) -> str:
        return self._durum

    # Stok durumunu doğrular ve günceller
    @durum.setter
    def durum(self, deger: str) -> None:
        # Yalnızca tanımlı stok durumlarına izin verilir
        gecerli_durumlar = ["in_stock", "low_stock", "out_of_stock"]
        if deger not in gecerli_durumlar:
            raise ValueError("Geçersiz stok durumu.")
        self._durum = deger

    # Alt sınıfların zorunlu uygulaması gereken soyut metotlar
    # Ürüne ait detay bilgisini döndürmesi gereken soyut metot
    @abstractmethod
    def urun_detaylarini_getir(self) -> str:
        pass

    # Depolama maliyetini hesaplaması gereken soyut metot
    @abstractmethod
    def depolama_maliyeti_hesapla(self) -> float:
        pass

    # Stok durumunu güncellemesi gereken soyut metot
    @abstractmethod
    def stok_durumunu_guncelle(self) -> None:
        pass

    # Ürün verilerinin geçerliliğini denetlemesi gereken soyut metot
    @abstractmethod
    def veri_dogrula(self) -> bool:
        pass

    # Nesnenin okunabilir metin temsilini döndürür
    def __str__(self) -> str:
        return (
            f"ID: {self._urun_id} | SKU: {self._stok_kodu} | Ad: {self._ad} |"
            f" Miktar: {self._miktar} | Konum: {self._konum} | Durum: {self._durum}"
        )

    # Nesnenin geliştiriciye yönelik temsil dizesini döndürür
    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(urun_id='{self._urun_id}',"
            f" stok_kodu='{self._stok_kodu}', ad='{self._ad}',"
            f" miktar={self._miktar}, konum='{self._konum}',"
            f" durum='{self._durum}')"
        )

    # İki ürün nesnesinin eşitliğini ürün ID ve stok koduna göre kontrol eder
    def __eq__(self, diger) -> object:
        if not isinstance(diger, DepoUrunTaban):
            return False
        return (
            self._urun_id == diger.urun_id
            and self._stok_kodu == diger.stok_kodu
        )