from typing import List, Optional, Union
from app.modules.module_1.base import DepoUrunTaban


# Depo ürün kayıtlarını bellekte tutan ve sorgulayan repository sınıfı
class DepoRepository:

    # Boş ürün listesini başlatır
    def __init__(self) -> None:
        self._veritabani: List[DepoUrunTaban] = []

    # Geçerli ve benzersiz ID'ye sahip ürünü depoya ekler
    def kayit_ekle(self, urun: DepoUrunTaban) -> bool:
        if not isinstance(urun, DepoUrunTaban):
            raise TypeError("Sadece DepoUrunTaban türünden nesneler eklenebilir.")
        for mevcut_urun in self._veritabani:
            if mevcut_urun.urun_id == urun.urun_id:
                return False
        self._veritabani.append(urun)
        return True

    # Belirtilen ürün ID'sine sahip kaydı listeden siler
    def kayit_sil(self, urun_id: str) -> bool:
        for urun in self._veritabani:
            if urun.urun_id == urun_id:
                self._veritabani.remove(urun)
                return True
        return False

    # Belirtilen ürün ID'sine göre eşleşen ürünü döndürür
    def id_ile_bul(self, urun_id: str) -> Optional[DepoUrunTaban]:
        for urun in self._veritabani:
            if urun.urun_id == urun_id:
                return urun
        return None

    # Stok durumuna göre ürünleri filtreleyip liste olarak döndürür
    def duruma_gore_filtrele(self, durum: str) -> List[DepoUrunTaban]:
        return [urun for urun in self._veritabani if urun.durum == durum]

    # Raf konumuna göre ürünleri filtreleyip liste olarak döndürür
    def konuma_gore_filtrele(self, konum: str) -> List[DepoUrunTaban]:
        return [urun for urun in self._veritabani if urun.konum == konum]

    # Kayıtlı tüm ürünlerin kopya listesini döndürür
    def tumunu_getir(self) -> List[DepoUrunTaban]:
        return list(self._veritabani)

    # Depodaki toplam ürün kaydı sayısını döndürür
    def kayit_sayisi(self) -> int:
        return len(self._veritabani)