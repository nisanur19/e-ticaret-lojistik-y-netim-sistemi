def urun_detaylarini_getir(self) -> str:
        return (
            f"Standart Ürün - Paketleme: {self._paketleme_turu}, Konum:"
            f" {self._konum}"
        )

    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 5.0

    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 10:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    def veri_dogrula(self) -> bool:
        return bool(self._urun_id and self._stok_kodu and self._miktar >= 0)


class KirilabilirUrun(DepoUrunTaban):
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

    @property
    def koruma_seviyesi(self) -> str:
        return self._koruma_seviyesi

    @koruma_seviyesi.setter
    def koruma_seviyesi(self, deger: str) -> None:
        if not deger:
            raise ValueError("Koruma seviyesi boş bırakılamaz.")
        self._koruma_seviyesi = deger

    def urun_detaylarini_getir(self) -> str:
        return (
            f"Kırılabilir Ürün - Koruma: {self._koruma_seviyesi}, Konum:"
            f" {self._konum}"
        )

    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 12.5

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
            and self._miktar >= 0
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
        saklama_sicakligi: float = -18.0,
    ):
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
            f"Soğuk Zincir Ürünü - Sıcaklık: {self._saklama_sicakligi}°C, Konum:"
            f" {self._konum}"
        )

    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 20.0

    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 15:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    def veri_dogrula(self) -> bool:
        return bool(self._urun_id and self._stok_kodu and self._miktar >= 0)
