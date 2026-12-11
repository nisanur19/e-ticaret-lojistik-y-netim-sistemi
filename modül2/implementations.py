from datetime import datetime,timedelta
from module2.base import OrderBase
# Standart teslimat süreli sipariş türünü temsil eder.
class StandartSiparis(OrderBase):
    # Standart sipariş alanlarını ve başlangıç toplam tutarını ayarlar.
    def __init__(self,siparis_id,musteri_adi,urunler,siparis_tarihi,teslimat_gunu=3):
        super().__init__(siparis_id,musteri_adi,urunler,siparis_tarihi)
        self.teslimat_gunu=teslimat_gunu
        self._toplam_tutar=self.tutar_hesapla()
    # Tahmini teslimat gün sayısını döndürür.
    @property
    def teslimat_gunu(self):
        return self._teslimat_gunu
    # Teslimat gün sayısını doğrulayarak günceller.
    @teslimat_gunu.setter
    def teslimat_gunu(self,deger):
        if deger<1:
            raise ValueError("Teslimat süresi en az 1 gün olmalıdır")
        self._teslimat_gunu=deger
    # Ürün ara toplamına göre standart sipariş tutarını hesaplar.
    def tutar_hesapla(self):
        tutar = self.ara_urun_hesaplama()
        self._toplam_tutar = round(tutar, 2)
        return self._toplam_tutar
    # Standart siparişin kısa özet metnini döndürür.
    def ozet_getir(self):
        return f"[Standart] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL | Teslimat: {self.teslimat_gunu} gün"
    
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") ,
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            teslimat_gunu=veri.get("teslimat_gunu", 3),
            )
# Ekspres teslimat ücretli sipariş türünü temsil eder.
class EkspresSiparis(OrderBase):
    # Ekspres sipariş alanlarını ve kargo dahil toplam tutarı ayarlar.
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, ekspres_ucreti=49.90):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.ekspres_ucreti = ekspres_ucreti
        self._toplam_tutar = self.tutar_hesapla()
    # Ekspres teslimat ücretini döndürür.
    @property
    def ekspres_ucreti(self):
        return self._ekspres_ucreti
    # Ekspres teslimat ücretini doğrulayarak günceller.
    @ekspres_ucreti.setter
    def ekspres_ucreti(self, deger):
        if deger < 0:
            raise ValueError("Hızlı teslimat ücreti negatif olamaz.")
        self._ekspres_ucreti = float(deger)
    # Ürün ara toplamına ekspres ücretini ekleyerek toplamı hesaplar.
    def tutar_hesapla(self):
        self._toplam_tutar = round(self.ara_urun_hesapla() + self.ekspres_ucreti, 2)
        return self._toplam_tutar
    # Ekspres siparişin özet bilgisini döndürür.
    def ozet_getir(self):
        return f"[Ekspres] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL (Kargo: +{self.ekspres_ucreti:.2f} TL)"
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id"),
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            ekspres_ucreti=veri.get("ekspres_ucreti", 49.90),
        )
# Kurumsal indirim ve vergi numarası içeren sipariş türünü temsil eder.
class KurumsalSiparis(OrderBase):
    # Kurumsal sipariş alanlarını ve indirimli toplam tutarı ayarlar
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, indirim_orani=0.15, vergi_no=""):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.indirim_orani = indirim_orani
        self.vergi_no = vergi_no
        self._toplam_tutar = self.tutar_hesapla()
    # Kurumsal indirim oranını döndürür.
    @property
    def indirim_orani(self):
        return self._indirim_orani
    # İndirim oranını 0.0 ile 0.50 aralığında doğrulayarak günceller.
    @indirim_orani.setter
    def indirim_orani(self, deger):
        if not (0.0 <= deger <= 0.50):
            raise ValueError("Kurumsal indirim oranı 0.0 ile 0.50 arasında olmalıdır.")
        self._indirim_orani = float(deger)
    # Vergi numarasını döndürür.
    @property
    def vergi_no(self):
        return self._vergi_no
    # Vergi numarasını metin olarak temizleyip günceller.
    @vergi_no.setter
    def vergi_no(self, deger):
        self._vergi_no = str(deger).strip()
    # İndirim oranını uygulayarak kurumsal sipariş tutarını hesaplar.
    def tutar_hesapla(self):
        ara_toplam = self.ara_urun_hesapla()
        indirimli_tutar = ara_toplam * (1.0 - self.indirim_orani)
        self._toplam_tutar = round(indirimli_tutar, 2)
        return self._toplam_tutar
    # Kurumsal siparişin özet bilgisini döndürür.
    def ozet_getir(self):
        return f"[Kurumsal] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL (İndirim: %{self.indirim_orani * 100:.0f})"
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") ,
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            indirim_orani=veri.get("indirim_orani", 0.15),
            vergi_no=veri.get("vergi_no", ""),
        )
# Hediye notu ve paketleme seçeneği sunan sipariş türünü temsil eder.
class HediyelikSiparis(OrderBase):
    # Hediyelik sipariş alanlarını ve başlangıç toplam tutarını ayarlar.
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, hediye_notu="", paketleme_ucreti=29.90, fatura_gizle=True):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.hediye_notu = hediye_notu
        self.paketleme_ucreti = paketleme_ucreti
        self.fatura_gizle = fatura_gizle
        self._toplam_tutar = self.tutar_hesapla()
    # Hediye notunu döndürür.
    @property
    def hediye_notu(self):
        return self._hediye_notu
    # Hediye notunu uzunluk kontrolüyle günceller.
    @hediye_notu.setter
    def hediye_notu(self, deger):
        if len(str(deger).strip()) > 200:
            raise ValueError("Hediye notu en fazla 200 karakter olabilir.")
        self._hediye_notu = str(deger).strip()
    # Hediye paketleme ücretini döndürür.
    @property
    def paketleme_ucreti(self):
        return self._paketleme_ucreti
    # Hediye paketleme ücretini doğrulayarak günceller.
    @paketleme_ucreti.setter
    def paketleme_ucreti(self, deger):
        if deger < 0:
            raise ValueError("Hediye paketleme ücreti negatif olamaz.")
        self._paketleme_ucreti = float(deger)
    # Ürün ara toplamına paketleme ücretini ekleyerek toplamı hesaplar.
    def tutar_hesapla(self):
        self._toplam_tutar = round(self.ara_urun_hesaplama() + self.paketleme_ucreti, 2)
        return self._toplam_tutar
    # Hediyelik sipariş özet bilgisini döndürür.
    def ozet_getir(self):
        irsaliye = "Fiyatsız İrsaliye" if self.fatura_gizle else "Standart Fatura"
        return f"[Hediyelik] {self.siparis_id} - {self.musteri_adi} | Tutar: {self.toplam_tutar:.2f} TL ({irsaliye})"
    # Sözlük verisinden hediyelik sipariş nesnesi üretir.
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") ,
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            hediye_notu=veri.get("hediye_notu", ""),
            paketleme_ucreti=veri.get("paketleme_ucreti", 29.90),
            fatura_gizle=veri.get("fatura_gizle", True),
        )
# Şubeden teslim alınan sipariş türünü temsil eder.
class MagazadanTeslimSiparis(OrderBase):
    def __init__(self, siparis_id, musteri_adi, urunler, siparis_tarihi, sube_kodu="SUBE-01", teslim_kodu="123456"):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.sube_kodu = sube_kodu
        self.teslim_kodu = teslim_kodu
        self._toplam_tutar = self.tutar_hesapla()
    # Şube kodunu döndürür.
    @property
    def sube_kodu(self):
        return self._sube_kodu
    # Şube kodunun 'SUBE-' ile başladığını doğrulayarak günceller.
    @sube_kodu.setter
    def sube_kodu(self, deger):
        if not str(deger).strip().upper().startswith("SUBE-"):
            raise ValueError("Şube kodu 'SUBE-' ile başlamalıdır (ör. SUBE-01).")
        self._sube_kodu = str(deger).strip().upper()
    # Teslim kodunu döndürür.
    @property
    def teslim_kodu(self):
        return self._teslim_kodu
    # Teslim kodunun 6 haneli rakam olduğunu doğrulayarak günceller.
    @teslim_kodu.setter
    def teslim_kodu(self, deger):
        if not str(deger).strip().isdigit() or len(str(deger).strip()) != 6:
            raise ValueError("Teslim kodu 6 haneli rakamlardan oluşmalıdır.")
        self._teslim_kodu = str(deger).strip()
    # Ürün ara toplamına göre mağazadan teslim tutarını hesaplar.
    def tutar_hesapla(self):
        self._toplam_tutar = round(self.ara_urun_hesapla(), 2)
        return self._toplam_tutar
    # Mağazadan teslim sipariş özet bilgisini döndürür.
    def ozet_getir(self):
        return f"[Mağazadan Teslim] {self.siparis_id} - {self.musteri_adi} | Şube: {self.sube_kodu} | Kod: {self.teslim_kodu}"
    # Sözlük verisinden mağazadan teslim sipariş nesnesi üretir.
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri.get("siparis_id") ,
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi", datetime.now()),
            sube_kodu=veri.get("sube_kodu", "SUBE-01"),
            teslim_kodu=veri.get("teslim_kodu", "123456"),
        )
# Sipariş oluşturma, durum geçişleri, filtreleme ve raporlama işlemlerini yönetir
class SiparisServisi:
    # Servisi sipariş repository nesnesiyle başlatır.
    def __init__(self, depo):
        self.depo = depo
    # Yeni siparişi tutarını hesaplayarak depoya ekler.
    def siparis_olustur(self, siparis):
        siparis.tutar_hesapla()
        self.depo.ekle(siparis)
        return siparis
    # Siparişi isteğe bağlı stok kontrolüyle onaylar.
    def siparis_onayla(self, siparis_id, stok_kontrolcu=None):
        siparis = self._mevcut_siparisi_getir(siparis_id)
        if stok_kontrolcu is not None:
            stok_kontrolcu(siparis.urunler)
        siparis.durum = "onaylandi"
        return siparis
    # Onaylanmış siparişi paketlenmiş duruma geçirir.
    def siparis_paketle(self, siparis_id):
        siparis = self._mevcut_siparisi_getir(siparis_id)
        if siparis.durum != "onaylandi":
            raise ValueError("Yalnızca onaylanmış sipariş paketlenebilir.")
        siparis.durum = "paketlendi"
        return siparis
    # Siparişi kurallara uygun şekilde iptal eder.
    def siparis_iptal_et(self, siparis_id):
        siparis = self._mevcut_siparisi_getir(siparis_id)
        siparis.durum = "iptal_edildi"
        return siparis
    # Belirtilen müşteriye ait siparişleri listeler.
    def musteriyi_siparis_ile_listele(self, musteri_adi):
        return self.depo.musteriye_gore_filtrele(musteri_adi)
    # Verilen tarihe ait günlük sipariş ve gelir raporunu üretir.
    def gunluk_rapor_olustur(self, rapor_tarihi):
        gunluk_siparisler = [
            s for s in self.depo.tumunu_getir()
            if s.siparis_tarihi.date() == rapor_tarihi.date()
        ]
        aktif_siparisler = [s for s in gunluk_siparisler if s.durum != "iptal_edildi"]
        toplam_gelir = round(sum(s.tutar_hesapla() for s in aktif_siparisler), 2)
        return {
            "tarih": rapor_tarihi.strftime("%Y-%m-%d"),
            "toplam_siparis": len(gunluk_siparisler),
            "aktif_siparis": len(aktif_siparisler),
            "iptal_edilen_siparis": len(gunluk_siparisler) - len(aktif_siparisler),
            "toplam_gelir": toplam_gelir,
        }
    # ID ile siparişi bulur, bulunamazsa ValueError fırlatır.
    def _mevcut_siparisi_getir(self, siparis_id):
        siparis = self.depo.id_ile_getir(siparis_id)
        if siparis is None:
            raise ValueError(f"Sipariş bulunamadı: {siparis_id}")
        return siparis
    # İptal edilmemiş siparişlerin türe göre adet ve tutar özetini çıkarır.
    def tur_bazli_ozet_cikar(self):
        rapor = {}
        for siparis in self.depo.tumunu_getir():
            if siparis.durum == "iptal_edildi":
                continue
            tur = siparis.__class__.__name__
            if tur not in rapor:
                rapor[tur] = {"adet": 0, "toplam_tutar": 0.0}
            rapor[tur]["adet"] += 1
            rapor[tur]["toplam_tutar"] = round(rapor[tur]["toplam_tutar"] + siparis.tutar_hesapla(), 2)
        return rapor
    # İptal edilmemiş siparişler arasında en çok satılan ürünü döndürür.
    def en_cok_satilan_urun(self):
        urun_adetleri = {}
        for siparis in self.depo.tumunu_getir():
            if siparis.durum == "iptal_edildi":
                continue
            for urun in siparis.urunler:
                ad = urun["ad"]
                urun_adetleri[ad] = urun_adetleri.get(ad, 0) + int(urun["adet"])
        en_cok_urun = None
        en_yuksek_adet = 0
        for ad, adet in urun_adetleri.items():
            if adet > en_yuksek_adet:
                en_yuksek_adet = adet
                en_cok_urun = (ad, adet)
        return en_cok_urun
# İndirim kuponlarının tanımlanmasını, doğrulanmasını ve uygulanmasını yönetir.
class KuponYoneticisi:
    # Boş kupon sözlüğü ile yöneticiyi başlatır.
    def __init__(self):
        self.kuponlar={}
    # Yeni indirim kuponu tanımlar ve kurallarını doğrular.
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
    # Kuponun geçerlilik, süre, limit ve minimum tutar şartlarını kontrol eder.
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
    # Geçerli kuponu siparişe uygular ve indirim detaylarını döndürür.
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
    # Belirtilen kuponu pasif duruma getirir.
    def kuponu_pasif_yap(self, kod):
        temiz_kod = str(kod).strip().lower()
        if temiz_kod not in self.kuponlar:
            raise ValueError(f"'{temiz_kod}' adında bir kupon bulunamadı.")
        self.kuponlar[temiz_kod]["aktif"] = False
        return True
    # Aktif durumdaki kuponların listesini döndürür.
    def aktif_kuponlari_listele(self):
        aktif_kupon_listesi = []
        for kupon in self.kuponlar.values():
            if kupon["aktif"]:
                aktif_kupon_listesi.append(kupon)
        return aktif_kupon_listesi
# Teslimatta nakit veya kart ödemeli sipariş türünü temsil eder.
class KapidaOdeme(OrderBase):
    max_sepet_limiti=6500
    kapida_odeme_ucreti=25.0
    kartli_odeme_komisyonu=0.0020
    # Kapıda ödeme sipariş alanlarını, limit kontrolünü ve toplam tutarı ayarlar.
    def __init__(self, siparis_id,musteri_adi,urunler,siparis_tarihi=None,odeme_tercihi="nakit",teslimat_adresi=""):
        super().__init__(siparis_id,musteri_adi,urunler,siparis_tarihi)
        self._sepet_limiti_kontrol_et()
        self.odeme_tercihi = odeme_tercihi
        self.teslimat_adresi = teslimat_adresi
        self._tahsilat_tamamlandi = False
        self._tahsil_edilen_tutar = 0.0
        self._toplam_tutar = self.tutar_hesapla()
    # Ödeme tercihini ('nakit' veya 'kart') döndürür.
    @property
    def odeme_tercihi(self):
            return self._odeme_tercihi
    # Ödeme tercihini doğrulayarak günceller.
    @odeme_tercihi.setter
    def odeme_tercihi(self, deger):
            temiz_tip = str(deger).strip().lower()
            if temiz_tip not in ("nakit", "kart"):
                raise ValueError("Kapıda ödeme tercihi sadece 'nakit' veya 'kart' olabilir.")
            self._odeme_tercihi = temiz_tip
    # Teslimat adresini döndürür.
    @property
    def teslimat_adresi(self):
            return self._teslimat_adresi
    # Teslimat adresini uzunluk kontrolüyle günceller.
    @teslimat_adresi.setter
    def teslimat_adresi(self, deger):
            temiz_adres=str(deger).strip()
            if len(temiz_adres)<8:
                raise ValueError("Teslimat adresi en az 8 karakter olmalıdır.")
            self._teslimat_adresi = temiz_adres
    # Tahsilatın tamamlanıp tamamlanmadığını döndürür.
    @property
    def tahsilat_tamamlandi(self):
            return self._tahsilat_tamamlandi
    # Kapıda ödeme için azami sepet tutarı sınırını kontrol eder.
    def _sepet_limiti_kontrol_et(self):
        ara_toplam = self.ara_urun_hesaplama()
        if ara_toplam > self.max_sepet_limiti:
            raise ValueError(f"Kapıda ödeme tutarı en fazla {self.max_sepet_limiti:.2f} TL olabilir.")
    # Ödeme yöntemine göre kapıda ödeme hizmet bedelini hesaplar.
    def tahsilat_hizmet_bedeli_hesapla(self):
        ara_toplam = self.ara_urun_hesaplama()
        if self._odeme_tercihi == "kart":
            kart_komisyonu = ara_toplam * self.kartli_odeme_komisyonu
            return round(self.kapida_odeme_ucreti + kart_komisyonu, 2)
        return round(self.kapida_odeme_ucreti, 2)
    # Hizmet bedelini ekleyerek kapıda ödeme toplam tutarını hesaplar.
    def tutar_hesapla(self):
        self._sepet_limiti_kontrol_et()
        ara_toplam = self.ara_urun_hesaplama()
        hizmet_bedeli = self.tahsilat_hizmet_bedeli_hesapla()
        self._toplam_tutar = round(ara_toplam + hizmet_bedeli, 2)
        return self._toplam_tutar
    # Teslimatta alınan ödemeyi doğrulayıp tahsilatı onaylar.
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
    # Kapıda ödeme sipariş özet bilgisini döndürür.
    def ozet_getir(self):
        if self._tahsilat_tamamlandi:
            tahsilat_durumu = "Tahsil Edildi"
        else:
            tahsilat_durumu = "Teslimatta Ödenecek"
        return (
            f"[Kapıda Ödeme - {self.odeme_tercihi.title()}] {self.siparis_id} - {self.musteri_adi} | "
            f"Tutar: {self.toplam_tutar:.2f} TL ({tahsilat_durumu})")
    # Sözlük verisinden kapıda ödeme sipariş nesnesi üretir.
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
            nesne._tahsil_edilen_tutar =  nesne.tutar_hesapla()
        return nesne
# Periyodik yenilenen ve indirimli abonelik sipariş türünü temsil eder.
class AbonelikSiparisi(OrderBase):
    periyot_indirimleri = {
        "aylik": 0.05,
        "uc_aylik": 0.10,
        "yillik": 0.20,
    }
    periyot_gunleri = {
        "aylik": 30,
        "uc_aylik": 90,
        "yillik": 365,
    }
    # Abonelik sipariş alanlarını ve toplam tutarını ayarlar.
    def __init__(
        self,
        siparis_id,
        musteri_adi,
        urunler,
        siparis_tarihi=None,
        periyot="aylik",
        donem_sayisi=1,
    ):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.periyot = periyot
        self.donem_sayisi = donem_sayisi
        self._abonelik_aktif = True
        self._toplam_tutar = self.tutar_hesapla()
    
    # Abonelik periyodunu döndürür.
    @property
    def periyot(self):
        return self._periyot
    # Abonelik periyodunu geçerli seçeneklere göre günceller.
    @periyot.setter
    def periyot(self, deger):
        temiz_periyot = str(deger).strip().lower()
        if temiz_periyot not in self.periyot_indirimleri:
            raise ValueError(f"Geçersiz abonelik periyodu: {deger}. İzin verilenler: {list(self.periyot_indirimleri.keys())}")
        self._periyot = temiz_periyot
    # Abonelik dönem sayısını döndürür.
    @property
    def donem_sayisi(self):
        return self._donem_sayisi
    # Abonelik dönem sayısını 1-24 aralığında doğrulayarak günceller.
    @donem_sayisi.setter
    def donem_sayisi(self, deger):
        sayi = int(deger)
        if sayi < 1 or sayi > 24:
            raise ValueError("Abonelik dönem sayısı 1 ile 24 arasında olmalıdır.")
        self._donem_sayisi = sayi
    # Aboneliğin aktiflik durumunu döndürür.
    @property
    def abonelik_aktif(self):
        return self._abonelik_aktif
    # Periyot ve dönem sayısına göre sonraki yenileme tarihini hesaplar.
    def sonraki_yenileme_tarihi(self):
        gun_farki = self.periyot_gunleri[self._periyot] * self._donem_sayisi
        return self.siparis_tarihi + timedelta(days=gun_farki)
    # Aktif aboneliği dondurulmuş duruma geçirir.
    def aboneligi_dondur(self):
        if self._durum == "iptal_edildi":
            raise ValueError("İptal edilmiş abonelik siparişi dondurulamaz.")
        if not self._abonelik_aktif:
            raise ValueError("Abonelik zaten pasif durumda.")
        self._abonelik_aktif = False
        return True
    # Dönem sayısı ve periyot indirimine göre abonelik tutarını hesaplar.
    def tutar_hesapla(self):
        ara_toplam = self.ara_urun_hesaplama()
        donemlik_toplam = ara_toplam * self._donem_sayisi
        indirim_orani = self.periyot_indirimleri[self._periyot]
        indirim_tutari = donemlik_toplam * indirim_orani
        self._toplam_tutar = round(donemlik_toplam - indirim_tutari, 2)
        return self._toplam_tutar
    # Abonelik sipariş özet bilgisini döndürür.
    def ozet_getir(self):
        durum_metni = "Aktif" if self._abonelik_aktif else "Donduruldu"
        sonraki_tarih = self.sonraki_yenileme_tarihi().strftime("%Y-%m-%d")
        return (
            f"[Abonelik - {self.periyot.upper()} x{self.donem_sayisi}] {self.siparis_id} - {self.musteri_adi} | "
            f"Tutar: {self._toplam_tutar:.2f} TL ({durum_metni}, Sonraki: {sonraki_tarih})"
        )
    # Sözlük verisinden abonelik siparişi nesnesi üretir.
    @classmethod
    def sozlukten_olustur(cls, veri):
        nesne = cls(
            siparis_id=veri["siparis_id"],
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            siparis_tarihi=veri.get("siparis_tarihi"),
            periyot=veri.get("periyot", "aylik"),
            donem_sayisi=veri.get("donem_sayisi", 1),
        )
        if veri.get("abonelik_aktif") is False:
            nesne._abonelik_aktif = False
        return nesne
# İleri çıkış tarihli ve kaporali ön sipariş türünü temsil eder.
class OnSiparis(OrderBase):
    minimum_kapora_orani = 0.25
    maksimum_kapora_orani = 0.60
    erken_rezervasyon_gunu = 30
    erken_rezervasyon_indirimi = 0.08
    # Ön sipariş alanlarını, çıkış tarihini ve toplam tutarını ayarlar.
    def __init__(
        self,
        siparis_id,
        musteri_adi,
        urunler,
        cikis_tarihi,
        siparis_tarihi=None,
        kapora_orani=0.30,
    ):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.cikis_tarihi = cikis_tarihi
        self.kapora_orani = kapora_orani
        self._kapora_odendi = False
        self._toplam_tutar = self.tutar_hesapla()
    # Ürünün çıkış tarihini döndürür.
    @property
    def cikis_tarihi(self):
        return self._cikis_tarihi
    # Çıkış tarihini doğrulayıp sipariş tarihinden ileri olacak şekilde günceller.
    @cikis_tarihi.setter
    def cikis_tarihi(self, deger):
        if isinstance(deger, datetime):
            tarih = deger
        elif isinstance(deger, str):
            tarih = datetime.fromisoformat(deger)
        else:
            raise ValueError("Geçersiz çıkış tarihi formatı.")
        if tarih <= self.siparis_tarihi:
            raise ValueError("Çıkış tarihi sipariş tarihinden ileri bir tarih olmalıdır.")
        self._cikis_tarihi = tarih
    # Kapora oranını döndürür.
    @property
    def kapora_orani(self):
        return self._kapora_orani
    # Kapora oranını izin verilen aralıkta doğrulayarak günceller.
    @kapora_orani.setter
    def kapora_orani(self, deger):
        oran = float(deger)
        if oran < self.minimum_kapora_orani or oran > self.maksimum_kapora_orani:
            raise ValueError(
                f"Kapora oranı {self.minimum_kapora_orani:.2f} ile {self.maksimum_kapora_orani:.2f} arasında olmalıdır."
            )
        self._kapora_orani = oran
    # Çıkış tarihine kalan gün sayısını hesaplar.
    def cikisa_kalan_gun(self):
        fark = self._cikis_tarihi - self.siparis_tarihi
        return fark.days
    # Toplam tutar üzerinden ödenecek kapora tutarını hesaplar.
    def kapora_tutari_hesapla(self):
        genel_toplam = self.tutar_hesapla()
        return round(genel_toplam * self._kapora_orani, 2)
    # Kapora düşüldükten sonra kalan bakiyeyi hesaplar.
    def kalan_bakiye_hesapla(self):
        genel_toplam = self.tutar_hesapla()
        kapora = self.kapora_tutari_hesapla()
        return round(genel_toplam - kapora, 2)
    # Ön sipariş kaporasının alındığını işaretler.
    def kaporayi_onayla(self):
        if self._durum == "iptal_edildi":
            raise ValueError("İptal edilmiş ön sipariş için kapora alınamaz.")
        self._kapora_odendi = True
        return True
    # Erken rezervasyon indirimini değerlendirerek ön sipariş tutarını hesaplar.
    def tutar_hesapla(self):
        ara_toplam = self.ara_urun_hesaplama()
        if self.cikisa_kalan_gun() >= self.erken_rezervasyon_gunu:
            indirim = ara_toplam * self.erken_rezervasyon_indirimi
            self._toplam_tutar = round(ara_toplam - indirim, 2)
        else:
            self._toplam_tutar = round(ara_toplam, 2)
        return self._toplam_tutar
    # Ön sipariş özet bilgisini döndürür.
    def ozet_getir(self):
        kapora = self.kapora_tutari_hesapla()
        cikis_metni = self._cikis_tarihi.strftime("%Y-%m-%d")
        return (
            f"[Ön Sipariş - Çıkış: {cikis_metni}] {self.siparis_id} - {self.musteri_adi} | "
            f"Toplam: {self.tutar_hesapla():.2f} TL (Kapora: {kapora:.2f} TL)"
        )
    # Sözlük verisinden ön sipariş nesnesi üretir.
    @classmethod
    def sozlukten_olustur(cls, veri):
        nesne = cls(
            siparis_id=veri["siparis_id"],
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            cikis_tarihi=veri["cikis_tarihi"],
            siparis_tarihi=veri.get("siparis_tarihi"),
            kapora_orani=veri.get("kapora_orani", 0.30),
        )
        if veri.get("kapora_odendi"):
            nesne._kapora_odendi = True
        return nesne
# Vadeli taksit planı oluşturan sipariş türünü temsil eder.
class TaksitliSiparis(OrderBase):
    vade_oranlari = {2: 0.0, 3: 0.03, 6: 0.07, 9: 0.11, 12: 0.15}
    # Taksitli sipariş alanlarını ve toplam tutarını ayarlar.
    def __init__(self, siparis_id, musteri_adi, urunler, taksit_sayisi=3, banka_adi="Genel Banka", siparis_tarihi=None):
        super().__init__(siparis_id, musteri_adi, urunler, siparis_tarihi)
        self.taksit_sayisi = taksit_sayisi
        self.banka_adi = banka_adi
        self._toplam_tutar = self.tutar_hesapla()
    # Taksit sayısını döndürür.
    @property
    def taksit_sayisi(self):
        return self._taksit_sayisi
    # Taksit sayısını tanımlı vade seçeneklerine göre günceller.
    @taksit_sayisi.setter
    def taksit_sayisi(self, deger):
        sayi = int(deger)
        if sayi not in self.vade_oranlari:
            raise ValueError(f"Geçersiz taksit sayısı: {sayi}. Seçenekler: {list(self.vade_oranlari.keys())}")
        self._taksit_sayisi = sayi
    # Banka adını döndürür.
    @property
    def banka_adi(self):
        return self._banka_adi
    # Banka adını doğrulayarak günceller.
    @banka_adi.setter
    def banka_adi(self, deger):
        temiz_banka = str(deger).strip()
        if len(temiz_banka) < 2:
            raise ValueError("Banka adı en az 2 karakter olmalıdır.")
        self._banka_adi = temiz_banka
   # Aylık taksit tutarını hesaplar.
    def aylik_taksit_tutari(self):
        return round(self.tutar_hesapla() / self._taksit_sayisi, 2)
    # Taksit numaraları ve vadeleriyle aylık ödeme planı üretir.
    def odeme_plani_olustur(self):
        plan = []
        aylik_tutar = self.aylik_taksit_tutari()
        for ay in range(1, self._taksit_sayisi + 1):
            vade_tarihi = (self.siparis_tarihi + timedelta(days=30 * ay)).strftime("%Y-%m-%d")
            plan.append({"taksit_no": ay, "vade_tarihi": vade_tarihi, "tutar": aylik_tutar})
        return plan
    # Vade oranını uygulayarak taksitli sipariş toplam tutarını hesaplar.
    def tutar_hesapla(self):
        ara_toplam = self.ara_urun_hesaplama()
        vade_orani = self.vade_oranlari[self._taksit_sayisi]
        self._toplam_tutar = round(ara_toplam * (1.0 + vade_orani), 2)
        return self._toplam_tutar
    # Taksitli sipariş özet bilgisini döndürür.
    def ozet_getir(self):
        return (
            f"[Taksitli - {self.taksit_sayisi}x {self.aylik_taksit_tutari():.2f} TL] {self.siparis_id} - "
            f"{self.musteri_adi} | Toplam: {self.tutar_hesapla():.2f} TL ({self.banka_adi})"
        )
    # Sözlük verisinden taksitli sipariş nesnesi üretir.
    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            siparis_id=veri["siparis_id"],
            musteri_adi=veri["musteri_adi"],
            urunler=veri["urunler"],
            taksit_sayisi=veri.get("taksit_sayisi", 3),
            banka_adi=veri.get("banka_adi", "Genel Banka"),
            siparis_tarihi=veri.get("siparis_tarihi"),
        )
# Sipariş iade taleplerinin oluşturulması ve onay/red süreçlerini yönetir.
class IadeYoneticisi:
    # İade yöneticisini depo nesnesi ve boş talep sözlüğüyle başlatır.
    def __init__(self, depo):
        self.depo = depo
        self._iade_talepleri = {}
    # Geçerli sipariş için yeni iade talebi kaydı oluşturur.
    def iade_talebi_olustur(self, talep_id, siparis_id, sebep):
        temiz_sebep = str(sebep).strip()
        if len(temiz_sebep) < 5:
            raise ValueError("İade sebebi en az 5 karakter olmalıdır.")
        if talep_id in self._iade_talepleri:
            raise ValueError(f"Bu iade talep ID zaten mevcut: {talep_id}")
        siparis = self.depo.id_ile_getir(siparis_id)
        if siparis is None:
            raise ValueError(f"İade edilecek sipariş bulunamadı: {siparis_id}")
        if siparis.durum == "iptal_edildi":
            raise ValueError("İptal edilmiş sipariş için iade talebi oluşturulamaz.")
        kayit = {
            "talep_id": talep_id,
            "siparis_id": siparis_id,
            "musteri_adi": siparis.musteri_adi,
            "iade_tutari": siparis.tutar_hesapla(),
            "sebep": temiz_sebep,
            "durum": "beklemede",
        }
        self._iade_talepleri[talep_id] = kayit
        return kayit
    # Beklemedeki iade talebini onaylar ve ilgili siparişi iptal eder.
    def iade_onayla(self, talep_id):
        talep = self._talebi_getir(talep_id)
        if talep["durum"] != "beklemede":
            raise ValueError("Yalnızca beklemedeki talepler onaylanabilir.")
        siparis = self.depo.id_ile_getir(talep["siparis_id"])
        siparis.durum = "iptal_edildi"
        talep["durum"] = "onaylandi"
        return talep
    # Beklemedeki iade talebini gerekçe belirterek reddeder.
    def iade_reddet(self, talep_id, red_nedeni):
        talep = self._talebi_getir(talep_id)
        if talep["durum"] != "beklemede":
            raise ValueError("Yalnızca beklemedeki talepler reddedilebilir.")
        if not str(red_nedeni).strip():
            raise ValueError("Red nedeni boş bırakılamaz.")
        talep["durum"] = "reddedildi"
        talep["red_nedeni"] = str(red_nedeni).strip()
        return talep
    # Kayıtlı tüm iade taleplerini liste olarak döndürür.
    def tum_talepleri_getir(self):
        return list(self._iade_talepleri.values())
    # Talep ID ile iade kaydını döndürür, bulunamazsa ValueError fırlatır.
    def _talebi_getir(self, talep_id):
        talep = self._iade_talepleri.get(talep_id)
        if talep is None:
            raise ValueError(f"İade talebi bulunamadı: {talep_id}")
        return talep
        