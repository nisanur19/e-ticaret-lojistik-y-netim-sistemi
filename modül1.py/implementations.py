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
    ):
        super().__init__(urun_id, stok_kodu, ad, miktar, konum, durum)
        self._paketleme_turu = paketleme_turu

    @property
    def paketleme_turu(self) -> str:
        return self._paketleme_turu

    @paketleme_turu.setter
    def paketleme_turu(self, deger: str) -> None:
        if not deger:
            raise ValueError("Paketleme türü boş bırakılamaz.")
        self._paketleme_turu = deger
