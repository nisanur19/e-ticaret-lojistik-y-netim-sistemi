from abc import ABC, abstractmethod
from datetime import datetime
class OrderBase(ABC):
    gecerli_durumlar=("olusturuldu","onaylandi","paketlendi","iptal_edildi")
    def __init__(self,siparis_id,urunler,siparis_tarihi:datetime=None):
        self._siparis_id=siparis_id
        self._musteri_adi=self._musteri_adi
        self._urunler=urunler
        self._siparis_tarihi=siparis_tarihi or datetime.now()
        self._durum="olusturuldu"
        self._toplam_tutar=0.0
    @property
    def siparis_id(self):
        return self._siparis_id
    @property
    def musteri_adi(self):
        return self._siparis_adi
    @musteri_adi.setter
    def musteri_adi(self,deger):
        if not deger or not deger.strip():
            raise ValueError("Müşteri adı boş olmaz.")
        self._musteri_adi=deger.strip()
    @property
    def durum(self):
        return self._durum
    @durum.setter
    def durum(self,yeni_durum):
        if yeni_durum not in self.gecerli_durumlar:
            raise ValueError(f"Geçersiz sipariş durumu:{yeni_durum}")
        self._durum=yeni_durum
    @property
    def toplam_tutar(self):
        return self.toplam_tutar
    @abstractmethod
    def tutar_hesapla(self):
        pass
    @abstractmethod
    def ozet_getir(self):
        pass
    def ara_urun_hesaplama(self):
        toplam=0.0
        for urun in self._urunler:
            toplam+=urun["fiyat"]*urun["adet"]
        return toplam
    @classmethod
    def gecerli_durumlari_goster(cls):
        return cls.gecerli_durumlar
    @staticmethod
    def urunleri_dogrula(urunler):
        if not isinstance(urunler,list):
            return False
        if len(urunler)==0:
            return False
        return True
    

