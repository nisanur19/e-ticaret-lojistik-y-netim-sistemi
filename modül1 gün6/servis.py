from typing import List, Optional
from app.modules.module_1.base import DepoUrunTaban
from app.modules.module_1.repository import DepoRepository


class TehlikeliMaddeUrun(DepoUrunTaban):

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

    @property
    def tehlike_sinifi(self) -> str:
        return self._tehlike_sinifi

    @tehlike_sinifi.setter
    def tehlike_sinifi(self, deger: str) -> None:
        if not deger:
            raise ValueError("Tehlike sınıfı boş bırakılamaz.")
        self._tehlike_sinifi = deger

    def urun_detaylarini_getir(self) -> str:
        return (
            f"Tehlikeli Madde - Sınıf: {self._tehlike_sinifi}, Konum:"
            f" {self._konum}"
        )

    def depolama_maliyeti_hesapla(self) -> float:
        return self._miktar * 35.0

    def stok_durumunu_guncelle(self) -> None:
        if self._miktar <= 0:
            self._durum = "out_of_stock"
        elif self._miktar < 8:
            self._durum = "low_stock"
        else:
            self._durum = "in_stock"

    def veri_dogrula(self) -> bool:
        return bool(
            self._urun_id
            and self._stok_kodu
            and self._miktar >= 0
            and self._tehlike_sinifi
        )


class DepoServisiGelistirilmis:

    def __init__(
        self, repository: DepoRepository, dusuk_stok_esigi: int = 10
    ) -> None:
        self._repository = repository
        self._dusuk_stok_esigi = dusuk_stok_esigi

    def urun_ekle(self, urun: DepoUrunTaban) -> bool:
        if not urun.veri_dogrula():
            raise ValueError("Ürün verileri geçersiz.")
        self._otomatik_durum_kontrolu(urun)
        return self._repository.kayit_ekle(urun)

    def miktar_guncelle_otomatik(self, urun_id: str, yeni_miktar: int) -> bool:
        if yeni_miktar < 0:
            raise ValueError("Negatif miktar girişi reddedildi.")
        urun = self._repository.id_ile_bul(urun_id)
        if not urun:
            return False
        urun.miktar = yeni_miktar
        self._otomatik_durum_kontrolu(urun)
        return True

    def _otomatik_durum_kontrolu(self, urun: DepoUrunTaban) -> None:
        if urun.miktar <= 0:
            urun.durum = "out_of_stock"
        elif urun.miktar < self._dusuk_stok_esigi:
            urun.durum = "low_stock"
        else:
            urun.durum = "in_stock"
