import json
from pathlib import Path
from .base import OrderBase
from .implementations import (
    StandartSiparis,
    EkspresSiparis,
    KurumsalSiparis,
    HediyelikSiparis,
    MagazadanTeslimSiparis,
    KapidaOdeme,
    AbonelikSiparisi,
    OnSiparis,
    TaksitliSiparis)
# Sipariş kayıtlarını bellek ve JSON dosyası üzerinde yönetir.
class SiparisDeposu:
    sinif_haritasi = {
        "StandartSiparis": StandartSiparis,
        "EkspresSiparis": EkspresSiparis,
        "KurumsalSiparis": KurumsalSiparis,
        "HediyelikSiparis": HediyelikSiparis,
        "MagazadanTeslimSiparis": MagazadanTeslimSiparis,
        "KapidaOdeme": KapidaOdeme,
        "AbonelikSiparisi": AbonelikSiparisi,
        "OnSiparis": OnSiparis,
        "TaksitliSiparis":TaksitliSiparis,
    }
    # Depoyu isteğe bağlı dosya yolu ile başlatır ve kayıtlı verileri yükler.
    def __init__(self, dosya_yolu=None):
        self._siparisler = {}
        self._dosya_yolu = Path(dosya_yolu) if dosya_yolu else None
        if self._dosya_yolu and self._dosya_yolu.exists():
            self.dosyadan_yukle()
    # Yeni sipariş nesnesini doğrulayıp depoya ekler.
    def ekle(self, siparis):
        if not isinstance(siparis, OrderBase):
            raise ValueError("Depoya yalnızca OrderBase nesneleri eklenebilir.")
        if siparis.siparis_id in self._siparisler:
            raise ValueError(f"Bu sipariş ID zaten kayıtlı: {siparis.siparis_id}")
        self._siparisler[siparis.siparis_id] = siparis
        self._otomatik_kaydet()
    # Verilen sipariş ID ile kaydı döndürür, bulunamazsa None verir.
    def id_ile_getir(self, siparis_id):
        return self._siparisler.get(siparis_id)
    # Mevcut sipariş kaydını günceller ve değişikliği kaydeder.
    def guncelle(self, siparis):
        if siparis.siparis_id not in self._siparisler:
            raise ValueError(f"Güncellenecek sipariş bulunamadı: {siparis.siparis_id}")
        self._siparisler[siparis.siparis_id] = siparis
        self._otomatik_kaydet()
    # Verilen sipariş ID ile kaydı depodan siler.
    def sil(self, siparis_id):
        if siparis_id not in self._siparisler:
            raise ValueError(f"Silinecek sipariş bulunamadı: {siparis_id}")
        del self._siparisler[siparis_id]
        self._otomatik_kaydet()
    # Depodaki tüm siparişleri liste olarak döndürür.
    def tumunu_getir(self):
        return list(self._siparisler.values())
    # Müşteri adına göre eşleşen siparişleri filtreler.
    def musteriye_gore_filtrele(self, musteri_adi):
        aranan = str(musteri_adi).strip().lower()
        return [s for s in self._siparisler.values() if aranan in s.musteri_adi.lower()]
    # Sipariş durumuna göre eşleşen kayıtları filtreler.
    def duruma_gore_filtrele(self, durum):
        return [s for s in self._siparisler.values() if s.durum == durum]
    # Tüm siparişleri alt sınıf alanlarıyla birlikte JSON dosyasına yazar.
    def dosyaya_kaydet(self):
        if not self._dosya_yolu:
            return
        veriler = []
        for siparis in self._siparisler.values():
            kayit = siparis.sozluge_cevir()
            if isinstance(siparis, KurumsalSiparis):
                kayit["vergi_no"] = siparis.vergi_no
            elif isinstance(siparis, EkspresSiparis):
                kayit["ekspres_ucreti"] = siparis.ekspres_ucreti
            elif isinstance(siparis, HediyelikSiparis):
                kayit["hediye_notu"] = siparis.hediye_notu
            elif isinstance(siparis, MagazadanTeslimSiparis):
                kayit["sube_kodu"] = siparis.sube_kodu
            elif isinstance(siparis, KapidaOdeme):
                kayit["odeme_tercihi"] = siparis.odeme_tercihi
                kayit["teslimat_adresi"] = siparis.teslimat_adresi
                kayit["tahsilat_tamamlandi"] = siparis.tahsilat_tamamlandi
            elif isinstance(siparis, AbonelikSiparisi):
                kayit["periyot"] = siparis.periyot
                kayit["donem_sayisi"] = siparis.donem_sayisi
                kayit["abonelik_aktif"] = siparis.abonelik_aktif
            elif isinstance(siparis, OnSiparis):
                kayit["cikis_tarihi"] = siparis.cikis_tarihi.isoformat()
                kayit["kapora_orani"] = siparis.kapora_orani
                kayit["kapora_odendi"] = siparis._kapora_odendi
            elif isinstance(siparis, TaksitliSiparis):
                kayit["taksit_sayisi"] = siparis.taksit_sayisi
                kayit["banka_adi"] = siparis.banka_adi
            veriler.append(kayit)
        self._dosya_yolu.write_text(json.dumps(veriler, ensure_ascii=False, indent=2), encoding="utf-8")
    # JSON dosyasındaki kayıtları okuyup ilgili sipariş nesnelerine dönüştürür.
    def dosyadan_yukle(self):
        if not self._dosya_yolu or not self._dosya_yolu.exists():
            return
        icerik = self._dosya_yolu.read_text(encoding="utf-8")
        if not icerik.strip():
            return
        veriler = json.loads(icerik)
        self._siparisler.clear()
        for kayit in veriler:
            sinif_adi = kayit.get("sinif")
            hedef_sinif = self.sinif_haritasi.get(sinif_adi)
            if hedef_sinif:
                nesne = hedef_sinif.sozlukten_olustur(kayit)
                if "durum" in kayit:
                    nesne.durum = kayit["durum"]
                self._siparisler[nesne.siparis_id] = nesne
    # Dosya yolu tanımlıysa değişiklikleri otomatik olarak diske kaydeder.
    def _otomatik_kaydet(self):
        if self._dosya_yolu:
            self.dosyaya_kaydet()