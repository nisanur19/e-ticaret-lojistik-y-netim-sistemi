from typing import List, Optional
from app.modules.module_1.base import DepoUrunTaban
from app.modules.module_1.repository import DepoRepository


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
