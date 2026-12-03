from datetime import datetime
from modüle2.base import SiparisTemel,GecersizSiparisVerisiHatasi
class StandartSiparis(SiparisTemel):
    def __init__(self,siparis_id,musteri_adi,urunler,siparis_tarihi,teslimat_gunu=3):
        super().__init__(siparis_id,musteri_adi,urunler)
        self.teslimat_gunu=self.teslimat_gunu
        self._toplam_tutar=self.toplam_hesapla()
    @property
    def teslimat_gunu(self):
        return self._teslimat_gunu
    @teslimat_gunu.setter
    def teslimat_gunu(self,deger):
        if deger<1:
            raise GecersizSiparisVerisiHatasi("Teslimat süresi en az 1 gün olmalıdır")
        self._teslimat_gunu=deger
    def toplam_hesapla(self):
        tutar = self.ara_toplam_hesapla()
        self._toplam_tutar = round(tutar, 2)
        return self._toplam_tutar
    def siparis_ozeti_getir(self):
        return f"[Standart] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL | Teslimat: {self.teslimat_gunu} gün"
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") or cls.siparis_id_uret("STD"),
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            teslimat_gunu=veri.get("teslimat_gunu", 3),
            )
class EkspresSiparis(SiparisTemel):
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, ekspres_ucreti=49.90):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.ekspres_ucreti = ekspres_ucreti
        self._toplam_tutar = self.toplam_hesapla()
    @property
    def ekspres_ucreti(self):
        return self._ekspres_ucreti
    @ekspres_ucreti.setter
    def ekspres_ucreti(self, deger):
        if deger < 0:
            raise GecersizSiparisVerisiHatasi("Hızlı teslimat ücreti negatif olamaz.")
        self._ekspres_ucreti = float(deger)
    def toplam_hesapla(self):
        self._toplam_tutar = round(self.ara_toplam_hesapla() + self.ekspres_ucreti, 2)
        return self._toplam_tutar
    def siparis_ozeti_getir(self):
        return f"[Ekspres] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL (Kargo: +{self.ekspres_ucreti:.2f} TL)"
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") or cls.siparis_id_uret("EXP"),
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            ekspres_ucreti=veri.get("ekspres_ucreti", 49.90),
        )
class KurumsalSiparis(SiparisTemel):
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, indirim_orani=0.15, vergi_no=""):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.indirim_orani = indirim_orani
        self.vergi_no = vergi_no
        self._toplam_tutar = self.toplam_hesapla()
    @property
    def indirim_orani(self):
        return self._indirim_orani
    @indirim_orani.setter
    def indirim_orani(self, deger):
        if not (0.0 <= deger <= 0.50):
            raise GecersizSiparisVerisiHatasi("Kurumsal indirim oranı 0.0 ile 0.50 arasında olmalıdır.")
        self._indirim_orani = float(deger)
    def toplam_hesapla(self):
        ara_toplam = self.ara_toplam_hesapla()
        indirimli_tutar = ara_toplam * (1.0 - self.indirim_orani)
        self._toplam_tutar = round(indirimli_tutar, 2)
        return self._toplam_tutar
    def siparis_ozeti_getir(self):
        return f"[Kurumsal] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL (İndirim: %{self.indirim_orani * 100:.0f})"
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") or cls.siparis_id_uret("CRP"),
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            indirim_orani=veri.get("indirim_orani", 0.15),
            vergi_no=veri.get("vergi_no", ""),
        )
class SiparisServisi:
    def __init__(self, depo):
        self.depo = depo
    def siparis_olustur(self, siparis):
        siparis.toplam_hesapla()
        self.depo.ekle(siparis)
        return siparis
    def siparis_onayla(self, siparis_id, stok_kontrolcu=None):
        siparis = self._mevcut_siparisi_getir(siparis_id)
        if stok_kontrolcu is not None:
            stok_kontrolcu(siparis.urunler)
        siparis.durum_ilerlet("approved")
        return siparis
    def siparis_paketle(self, siparis_id):
        siparis = self._mevcut_siparisi_getir(siparis_id)
        siparis.durum_ilerlet("packed")
        return siparis
    def siparis_iptal_et(self, siparis_id):
        siparis = self._mevcut_siparisi_getir(siparis_id)
        siparis.durum_ilerlet("cancelled")
        return siparis
    def musteriyi_siparis_ile_listele(self, musteri_adi):
        return self.depo.musteriye_gore_filtrele(musteri_adi)
    def gunluk_rapor_olustur(self, rapor_tarihi):
        gunluk_siparisler = [
            s for s in self.depo.tumunu_getir()
            if s.siparis_tarihi.date() == rapor_tarihi.date()
        ]
        aktif_siparisler = [s for s in gunluk_siparisler if s.durum != "cancelled"]
        toplam_gelir = round(sum(s.toplam_hesapla() for s in aktif_siparisler), 2)
        return {
            "tarih": rapor_tarihi.strftime("%Y-%m-%d"),
            "toplam_siparis": len(gunluk_siparisler),
            "aktif_siparis": len(aktif_siparisler),
            "iptal_edilen_siparis": len(gunluk_siparisler) - len(aktif_siparisler),
            "toplam_gelir": toplam_gelir,
        }
    def _mevcut_siparisi_getir(self, siparis_id):
        siparis = self.depo.id_ile_getir(siparis_id)
        if siparis is None:
            raise GecersizSiparisVerisiHatasi(f"Sipariş bulunamadı: {siparis_id}")
        return siparis
        