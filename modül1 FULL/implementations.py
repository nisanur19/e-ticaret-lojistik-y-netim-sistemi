# Standart depo ürünlerini temsil eden sınıf
class StandartUrun(DepoUrunTaban):
    #standart ürün alanlarını ve paketleme bilgisini içerir
    # Standart ürün nesnesini ve paketleme türünü başlatır
    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
        paketleme_turu: str = "Standart Kutu",
    ):
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        self._paketleme_turu = paketleme_turu

    # Paketleme türünü döndürür
    @property
    def paketleme_turu(self) -> str:
        return self._paketleme_turu

    # Paketleme türünü doğrular ve günceller
    @paketleme_turu.setter
    def paketleme_turu(self, deger: str) -> None:
    #boş paketleme türüne izin vermez
        if not deger:
            raise ValueError("Paketleme türü boş bırakılamaz.")
        self._paketleme_turu = deger
        # Standart ürünün paketleme ve konum detayını metin olarak döndürür
        def urun_detaylarini_getir(self) -> str:
         return (
            f"Standart Ürün - Paketleme: {self._paketleme_turu}, Konum:"
            f" {self._konum}"
        )

    # Standart ürün için toplam depolama maliyetini hesaplar
    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 5.0

    # Stok miktarına göre ürün durumunu günceller
    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 10:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    # Ürün kimliği, stok kodu ve miktarın geçerliliğini kontrol eder
    def veri_dogrula(self) -> bool:
        return bool(self._urun_id and self._stok_kodu and self._miktar >= 0)


# Kırılabilir depo ürünlerini temsil eden sınıf
class KirilabilirUrun(DepourunTaban):
#kırılabilir ürün alanlarını ve koruma seviyesini başlatır
    # Kırılabilir ürün nesnesini ve koruma seviyesini başlatır
    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
        koruma_seviyesi: str = "Yüksek Koruma",
    ):
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        self._koruma_seviyesi = koruma_seviyesi

    # Koruma seviyesini döndürür
    @property
    def koruma_seviyesi(self) -> str:
        return self._koruma_seviyesi

    # Koruma seviyesini doğrular ve günceller
    @koruma_seviyesi.setter
    def koruma_seviyesi(self, deger: str) -> None:
    #koruma seviyesinin boş geçilmesini engeller
        if not deger:
            raise ValueError("Koruma seviyesi boş bırakılamaz.")
        self._koruma_seviyesi = deger

    # Kırılabilir ürünün koruma ve konum detayını metin olarak döndürür
    def urun_detaylarini_getir(self) -> str:
        return (
            f"Kırılabilir Ürün - Koruma: {self._koruma_seviyesi}, Konum:"
            f" {self._konum}"
        )

    # Kırılabilir ürün için toplam depolama maliyetini hesaplar
    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 12.5
#stok adedine göre ürün durumunu otomatik günceller
    # Stok miktarına göre kırılabilir ürünün durumunu günceller
    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 5:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"
#zorunlu alanların ve koruma seviyesinin dolu olduğunu doğrular
    # Kimlik, stok kodu, miktar ve koruma seviyesinin geçerliliğini kontrol eder
    def veri_dogrula(self) -> bool:
        return bool(
            self._urun_id
            and self._stok_kodu
            and self._miktar >= 0
            and self._koruma_seviyesi
        )


# Soğuk zincir gerektiren depo ürünlerini temsil eden sınıf
class SogukZincirUrunu(DepoUrunTaban):
    #soğuk zincir ürününü ve varsayılan saklama sıcaklığını başlatır
    # Soğuk zincir ürün nesnesini ve saklama sıcaklığını başlatır
    def __init__(
        self,
        urun_id: str,
        stok_kodu: str,
        ad: str,
        miktar: int,
        konum: str,
        durum: str = "in_stock",
        saklama_sicakligi: float = -18.0,
    ):
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        self._saklama_sicakligi = saklama_sicakligi

    # Saklama sıcaklığını döndürür
    @property
    def saklama_sicakligi(self) -> float:
        return self._saklama_sicakligi
#hedef saklama sıcaklığını günceller
    # Saklama sıcaklığını günceller
    @saklama_sicakligi.setter
    def saklama_sicakligi(self, deger: float) -> None:
        self._saklama_sicakligi = deger

    # Soğuk zincir ürününün sıcaklık ve konum detayını metin olarak döndürür
    def urun_detaylarini_getir(self) -> str:
        return (
            f"Soğuk Zincir Ürünü - Sıcaklık: {self._saklama_sicakligi}°C, Konum:"
            f" {self._konum}"
        )
#soğuk zincir ürünleri için birim başı depolama maliyetini hesaplar
    # Soğuk zincir ürünü için toplam depolama maliyetini hesaplar
    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 20.0

    # Stok miktarına göre soğuk zincir ürününün durumunu günceller
    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 15:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"
#zorunlu kimlik ,stok kodu ve pozitif miktar bilgisini kontrol eder
    # Ürün kimliği, stok kodu ve miktarın geçerliliğini kontrol eder
    def veri_dogrula(self) -> bool:
        return bool(self._urun_id and self._stok_kodu and self._miktar >= 0)