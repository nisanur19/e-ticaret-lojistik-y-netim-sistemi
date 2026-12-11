from abc import ABC, abstractmethod
from datetime import datetime
# Sipariş sınıfları için soyut temel sınıfı tanımlandı.
class OrderBase(ABC):
    gecerli_durumlar=("olusturuldu","onaylandi","paketlendi","iptal_edildi")
    # Sipariş temel alanlarını doğruluyor ve başlangıç değerlerini atıyor.
    def __init__(self,siparis_id,musteri_adi,urunler,siparis_tarihi:datetime=None):
        if not self.siparis_id_dogrula(siparis_id):
            raise ValueError("Geçersiz sipariş ID.")
        if not self.urunleri_dogrula(urunler):
            raise ValueError("Sipariş ürünleri geçersiz veya boş.")
        self._siparis_id=siparis_id
        self._musteri_adi=musteri_adi
        self._urunler=urunler
        self._siparis_tarihi=siparis_tarihi or datetime.now()
        self._durum="olusturuldu"
        self._toplam_tutar=0.0
    # Sipariş kimliğini döndürür.
    @property
    def siparis_id(self):
        return self._siparis_id
    # Müşteri adını döndürür.
    @property
    def musteri_adi(self):
        return self._musteri_adi
    # Müşteri adını tip ve boşluk kontrolüyle günceller.
    @musteri_adi.setter
    def musteri_adi(self,deger):
        if not isinstance( deger,str )or not deger.strip():
            raise ValueError("Müşteri adı boş olmaz.")
        self._musteri_adi=deger.strip()
   # Sipariş ürün listesini döndürür.
    @property
    def urunler(self):
        return self._urunler
    # Sipariş ürün listesini doğrulayarak günceller.
    @urunler.setter
    def urunler(self,deger):
        if not self.urunleri_dogrula(deger):
            raise ValueError("Sipariş ürünleri geçersiz veya boş.")
        self._urunler=deger
    # Sipariş tarihini döndürür.
    @property
    def siparis_tarihi(self):
        return self._siparis_tarihi
    # Sipariş durumunu döndürür.
    @property
    def durum(self):
        return self._durum
    # Geçerli durumları ve paketlenmiş sipariş iptalini kontrol ederek durumu günceller.
    @durum.setter
    def durum(self,yeni_durum):
        if yeni_durum not in self.gecerli_durumlar:
            raise ValueError(f"Geçersiz sipariş durumu:{yeni_durum}")
        if self._durum == "paketlendi" and yeni_durum == "iptal_edildi":
            raise ValueError("Paketlenmiş sipariş iptal edilemez.")
        self._durum=yeni_durum
    # Toplam sipariş tutarını döndürür.
    @property
    def toplam_tutar(self):
        return self._toplam_tutar
    # Toplam tutarı doğrulayarak günceller.
    @toplam_tutar.setter
    def toplam_tutar(self, deger):
        if not self.tutar_dogrula(deger):
            raise ValueError("Toplam tutar negatif olamaz.")
        self._toplam_tutar = round(float(deger), 2)
    # Alt sınıfların tutar hesaplama kuralını tanımlamasını sağlar.
    @abstractmethod
    def tutar_hesapla(self):
        pass
    # Alt sınıfların sipariş özet bilgisini üretmesini sağlar.
    @abstractmethod
    def ozet_getir(self):
        pass
   # Ürünlerin fiyat ve adetine göre ara toplamı hesaplar. 
    def ara_urun_hesaplama(self):
        toplam=0.0
        for urun in self._urunler:
            toplam+=urun["fiyat"]*urun["adet"]
        return toplam
    # Siparişteki toplam ürün adedini döndürür.
    def toplam_urun_adedi(self):
        return sum(int(urun.get("adet", 0)) for urun in self._urunler)
    # Geçerli sipariş durumlarını döndürür.
    @classmethod
    def gecerli_durumlari_goster(cls):
        return cls.gecerli_durumlar
    # Sözlük verisinden sipariş nesnesi üretir
    @classmethod
    def sozlukten_olustur(cls, veri: dict):
        return cls(
            siparis_id=veri["siparis_id"],
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi"))
    # Ürün listesinin boş olmayan bir liste olduğunu doğrular.
    @staticmethod
    def urunleri_dogrula(urunler):
        if not isinstance(urunler,list):
            return False
        if len(urunler)==0:
            return False
        return True
    # Sipariş ID'sinin en az 4 karakter ve boşluksuz olduğunu doğrular.
    @staticmethod
    def siparis_id_dogrula(siparis_id):
        temiz_id = str(siparis_id).strip()
        return len(temiz_id) >= 4 and " " not in temiz_id
    # Tutarın sıfırdan büyük veya eşit sayısal değer olduğunu doğrular.
    @staticmethod
    def tutar_dogrula(tutar):
        try:
            return float(tutar) >= 0.0
        except (TypeError, ValueError):
            return False
    

