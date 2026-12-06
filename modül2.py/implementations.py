from datetime import datetime
from modüle2.base import OrderBase
class StandartSiparis(OrderBase):
    def __init__(self,siparis_id,musteri_adi,urunler,siparis_tarihi,teslimat_gunu=3):
        super().__init__(siparis_id,musteri_adi,urunler)
        self.teslimat_gunu=teslimat_gunu
        self.siparis_tarihi=siparis_tarihi
        self.musteri_adi=musteri_adi
        self._toplam_tutar=self.toplam_hesapla()
    @property
    def teslimat_gunu(self):
        return self._teslimat_gunu
    @teslimat_gunu.setter
    def teslimat_gunu(self,deger):
        if deger<1:
            raise ValueError("Teslimat süresi en az 1 gün olmalıdır")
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
class EkspresSiparis(OrderBase):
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
            raise ValueError("Hızlı teslimat ücreti negatif olamaz.")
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
class KurumsalSiparis(OrderBase):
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
            raise ValueError("Kurumsal indirim oranı 0.0 ile 0.50 arasında olmalıdır.")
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
class HediyelikSiparis(OrderBase):
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, hediye_notu="", paketleme_ucreti=29.90, fatura_gizle=True):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.hediye_notu = hediye_notu
        self.paketleme_ucreti = paketleme_ucreti
        self.fatura_gizle = fatura_gizle
        self._toplam_tutar = self.toplam_hesapla()
    @property
    def hediye_notu(self):
        return self._hediye_notu
    @hediye_notu.setter
    def hediye_notu(self, deger):
        if len(str(deger).strip()) > 200:
            raise ValueError("Hediye notu en fazla 200 karakter olabilir.")
        self._hediye_notu = str(deger).strip()
    @property
    def paketleme_ucreti(self):
        return self._paketleme_ucreti
    @paketleme_ucreti.setter
    def paketleme_ucreti(self, deger):
        if deger < 0:
            raise ValueError("Hediye paketleme ücreti negatif olamaz.")
        self._paketleme_ucreti = float(deger)
    def toplam_hesapla(self):
        self._toplam_tutar = round(self.ara_toplam_hesapla() + self.paketleme_ucreti, 2)
        return self._toplam_tutar
    def siparis_ozeti_getir(self):
        irsaliye = "Fiyatsız İrsaliye" if self.fatura_gizle else "Standart Fatura"
        return f"[Hediyelik] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL ({irsaliye})"
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") or cls.siparis_id_uret("HDY"),
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            hediye_notu=veri.get("hediye_notu", ""),
            paketleme_ucreti=veri.get("paketleme_ucreti", 29.90),
            fatura_gizle=veri.get("fatura_gizle", True),
        )
class MagazadanTeslimSiparis(OrderBase):
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, sube_kodu="SUBE-01", teslim_kodu="123456"):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.sube_kodu = sube_kodu
        self.teslim_kodu = teslim_kodu
        self._toplam_tutar = self.toplam_hesapla()
    @property
    def sube_kodu(self):
        return self._sube_kodu
    @sube_kodu.setter
    def sube_kodu(self, deger):
        if not str(deger).strip().upper().startswith("SUBE-"):
            raise ValueError("Şube kodu 'SUBE-' ile başlamalıdır (ör. SUBE-01).")
        self._sube_kodu = str(deger).strip().upper()
    @property
    def teslim_kodu(self):
        return self._teslim_kodu
    @teslim_kodu.setter
    def teslim_kodu(self, deger):
        if not str(deger).strip().isdigit() or len(str(deger).strip()) != 6:
            raise ValueError("Teslim kodu 6 haneli rakamlardan oluşmalıdır.")
        self._teslim_kodu = str(deger).strip()
    def toplam_hesapla(self):
        self._toplam_tutar = round(self.ara_toplam_hesapla(), 2)
        return self._toplam_tutar
    def siparis_ozeti_getir(self):
        return f"[Mağazadan Teslim] {self.siparis_id} - {self.musteri_adi} | Şube: {self.sube_kodu} | Kod: {self.teslim_kodu}"
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") or cls.siparis_id_uret("MGZ"),
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            sube_kodu=veri.get("sube_kodu", "SUBE-01"),
            teslim_kodu=veri.get("teslim_kodu", "123456"),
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
            raise ValueError(f"Sipariş bulunamadı: {siparis_id}")
        return siparis
class KuponYoneticisi:
    def __init__(self):
        self.kuponlar={}
    def kupon_tanimlama(self,kod,indirim_orani,min_tutar=0.0,son_kullanma_tarihi=None,kullanim_limit=100):
        temiz_kod=str(kod).strip().lower()
        if len(temiz_kod)<3:
            raise ValueError("Kupon kodu en az 3 karakterli olmalı.")
        if temiz_kod in self.kuponlar:
            raise ValueError(f"{temiz_kod} kupon kodu zaten tanımlıdır.")
        if not (0.0 < float(indirim_orani) <= 0.80):
            raise ValueError("Kupon indirim oranı 0.0 ile 0.80 arasında olmalıdır.")
        if float(min_tutar) < 0:
            raise ValueError("Min sepet tutarı negatif olmaz.")
        if int(kullanim_limit) <= 0:
            raise ValueError("Kullanım limiti en az 1 olmalıdır.")
        self.kuponlar[temiz_kod] = {
            "kod": temiz_kod,
            "indirim_orani": float(indirim_orani),
            "min_tutar": float(min_tutar),
            "son_kullanma_tarihi": son_kullanma_tarihi,
            "kullanim_limit": int(kullanim_limit),
            "kullanilan_adet": 0,
            "aktif": True,
        }
    def kupon_dogrula(self, kod, sepet_tutari):
        temiz_kod = str(kod).strip().lower()
        kupon = self.kuponlar.get(temiz_kod)
        if not kupon:
            raise ValueError(f"'{temiz_kod}' geçersiz bir kupon kodudur.")
        if not kupon["aktif"]:
            raise ValueError(f"'{temiz_kod}' kuponu pasif durumdadır.")
        if kupon["kullanilan_adet"] >= kupon["kullanim_limit"]:
            raise ValueError(f"'{temiz_kod}' kuponunun kullanım limiti dolmuştur.")
        if kupon["son_kullanma_tarihi"] and datetime.now() > kupon["son_kullanma_tarihi"]:
            raise ValueError(f"'{temiz_kod}' kuponunun süresi dolmuştur.")
        if float(sepet_tutari) < kupon["min_tutar"]:
            raise ValueError(f"Bu kupon için minimum sepet tutarı {kupon['min_tutar']:.2f} TL olmalıdır.")
        return kupon
    def indirim_uygula(self, siparis, kod):
        if not isinstance(siparis, OrderBase):
            raise ValueError("Kupon yalnızca geçerli bir sipariş nesnesine uygulanabilir.")
        mevcut_tutar = siparis.tutar_hesapla()
        kupon = self.kupon_dogrula(kod, mevcut_tutar)
        indirim_tutari = round(mevcut_tutar * kupon["indirim_orani"], 2)
        indirimli_tutar = round(mevcut_tutar - indirim_tutari, 2)
        kupon["kullanilan_adet"] += 1
        return {
            "siparis_id": siparis.siparis_id,
            "kupon_kodu": kupon["kod"],
            "eski_tutar": mevcut_tutar,
            "indirim_tutari": indirim_tutari,
            "yeni_tutar": indirimli_tutar,
        }
    def kuponu_pasif_yap(self, kod):
        temiz_kod = str(kod).strip().lower()
        if temiz_kod not in self.kuponlar:
            raise ValueError(f"'{temiz_kod}' adında bir kupon bulunamadı.")
        self.kuponlar[temiz_kod]["aktif"] = False
        return True
    def aktif_kuponlari_listele(self):
        aktif_kupon_listesi = []
        for kupon in self.kuponlar.values():
            if kupon["aktif"]:
                aktif_kupon_listesi.append(kupon)
        return aktif_kupon_listesi
class KapidaOdeme(OrderBase):
    max_sepet_limiti=6500
    kapida_odeme_ucreti=25.0
    kartli_odeme_komisyonu=0.0020
    def __init__(self,
                 siparis_id,
                 musteri_adi,
                 urunler,
                 siparis_tarihi=None,
                 odeme_tercihi="nakit",
                 teslimat_adresi=""):
        super().__init__(siparis_id,musteri_adi,urunler,siparis_tarihi)
        self._sepet_limiti_kontrol_et()
        self.odeme_tercihi = odeme_tercihi
        self.teslimat_adresi = teslimat_adresi
        self._tahsilat_tamamlandi = False
        self._tahsil_edilen_tutar = 0.0
        self._toplam_tutar = self.tutar_hesapla()
    @property
    def odeme_tercihi(self):
            return self._odeme_tercihi
    @odeme_tercihi.setter
    def odeme_tercihi(self, deger):
            temiz_tip = str(deger).strip().lower()
            if temiz_tip not in ("nakit", "kart"):
                raise ValueError("Kapıda ödeme tercihi sadece 'nakit' veya 'kart' olabilir.")
            self._odeme_tercihi = temiz_tip
    @property
    def teslimat_adresi(self):
            return self._teslimat_adresi
    @teslimat_adresi.setter
    def teslimat_adresi(self, deger):
            temiz_adres=str(deger).strip()
            if len(temiz_adres)<8:
                raise ValueError("Teslimat adresi en az 8 karakter olmalıdır.")
            self._teslimat_adresi = temiz_adres
    @property
    def tahsilat_tamamlandi(self):
            return self._tahsilat_tamamlandi
    def _sepet_limiti_kontrol_et(self):
        ara_toplam = self.ara_urun_hesaplama()
        if ara_toplam > self.max_sepet_limiti:
            raise ValueError(f"Kapıda ödeme tutarı en fazla {self.max_sepet_limiti:.2f} TL olabilir.")
    def tahsilat_hizmet_bedeli_hesapla(self):
        ara_toplam = self.ara_urun_hesaplama()
        if self._odeme_tercihi == "kart":
            kart_komisyonu = ara_toplam * self.kartli_odeme_komisyonu
            return round(self.kapida_odeme_ucreti + kart_komisyonu, 2)
        return round(self.kapida_odeme_ucreti, 2)
    def tutar_hesapla(self):
        self._sepet_limiti_kontrol_et()
        ara_toplam = self.ara_urun_hesaplama()
        hizmet_bedeli = self.tahsilat_hizmet_bedeli_hesapla()
        self._toplam_tutar = round(ara_toplam + hizmet_bedeli, 2)
        return self._toplam_tutar
    def tahsilati_onayla(self, odenen_tutar):
        if self._durum == "iptal_edildi":
            raise ValueError("İptal edilmiş sipariş için tahsilat yapılamaz.")
        if self._tahsilat_tamamlandi:
            raise ValueError("Bu siparişin tahsilatı zaten tamamlanmış.")
        beklenen_tutar = self.tutar_hesapla()
        if round(float(odenen_tutar), 2) != beklenen_tutar:
            raise ValueError(f"Eksik veya hatalı ödeme: Beklenen {beklenen_tutar:.2f} TL, alınan {float(odenen_tutar):.2f} TL.")
        self._tahsil_edilen_tutar = beklenen_tutar
        self._tahsilat_tamamlandi = True
        return True
    def ozet_getir(self):
        if self._tahsilat_tamamlandi:
            tahsilat_durumu = "Tahsil Edildi"
        else:
            tahsilat_durumu = "Teslimatta Ödenecek"
        return (
            f"[Kapıda Ödeme - {self.odeme_tercihi.title()}] {self.siparis_id} - {self.musteri_adi} | "
            f"Tutar: {self.toplam_tutar:.2f} TL ({tahsilat_durumu})")
    @classmethod
    def sozlukten_olustur(cls, veri):
        nesne = cls(
            siparis_id=veri["siparis_id"],
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            odeme_tercihi=veri.get("odeme_tercihi", "nakit"),
            teslimat_adresi=veri.get("teslimat_adresi", "Merkez Mahallesi No:1"),)
        if veri.get("tahsilat_tamamlandi"):
            nesne._tahsilat_tamamlandi = True
            nesne._tahsil_edilen_tutar = nesne.toplam_tutar
        return nesne
        
        