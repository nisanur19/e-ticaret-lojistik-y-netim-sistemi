 class ParselServisi:

    def __init__(self, repository):
        if repository is None:
            raise ValueError("Repository nesnesi bos olamaz.")

        self.repository = repository

    def parsel_ekle(self, parsel):
        if parsel is None:
            raise ValueError("Eklenecek parsel bos olamaz.")

        mevcut = self.repository.id_ile_bul(parsel.parsel_id)
        if mevcut is not None:
            raise ValueError("Bu parsel ID zaten kayitli.")

        return self.repository.ekle(parsel)

    def parsel_sil(self, parsel_id):
        if not isinstance(parsel_id, int) or isinstance(parsel_id, bool) or parsel_id <= 0:
            raise ValueError("Parsel ID pozitif bir tam sayi olmalidir.")

        parsel = self.repository.id_ile_bul(parsel_id)
        if parsel is None:
            raise ValueError("Silinecek parsel bulunamadi.")

        if parsel.durum != "bos":
            raise ValueError("Sadece bos durumdaki parseller silinebilir.")

        return self.repository.sil(parsel_id)

    def parsel_getir(self, parsel_id):
        if not isinstance(parsel_id, int) or isinstance(parsel_id, bool) or parsel_id <= 0:
            raise ValueError("Parsel ID pozitif bir tam sayi olmalidir.")

        parsel = self.repository.id_ile_bul(parsel_id)
        if parsel is None:
            raise ValueError("Parsel bulunamadi.")

        return parsel

    def tum_parselleri_listele(self):
        return self.repository.tumunu_getir()

    def parsele_urun_ek(self, parsel_id, urun_adi):
        parsel = self.parsel_getir(parsel_id)

        if not isinstance(urun_adi, str) or not urun_adi.strip():
            raise ValueError("Urun adi bos birakilamaz.")

        if not parsel.ekilebilir_mi():
            raise ValueError("Sadece bos parsellere ekim yapilabilir.")

        return parsel.urun_ek(urun_adi.strip())

    def parselden_urun_kaldir(self, parsel_id):
        parsel = self.parsel_getir(parsel_id)

        if parsel.urun_adi is None:
            raise ValueError("Parselde kaldirilacak urun bulunmuyor.")

        return parsel.urun_kaldir()

    def parsel_durumu_guncelle(self, parsel_id, yeni_durum):
        parsel = self.parsel_getir(parsel_id)

        if not parsel.durum_gecerli_mi(yeni_durum):
            raise ValueError("Gecersiz parsel durumu.")

        return parsel.durum_guncelle(yeni_durum)

    def parseli_buyuyor_yap(self, parsel_id):
        parsel = self.parsel_getir(parsel_id)
        return parsel.buyuyor_olarak_isaretle()

    def parseli_hasada_hazir_yap(self, parsel_id):
        parsel = self.parsel_getir(parsel_id)
        return parsel.hasada_hazir_olarak_isaretle()

    def urune_gore_listele(self, urun_adi):
        if not isinstance(urun_adi, str) or not urun_adi.strip():
            raise ValueError("Aranacak urun adi metin olmalidir.")

        aranan = urun_adi.strip().lower()
        sonuc = []

        for parsel in self.repository.tumunu_getir():
            if parsel.urun_adi is not None and parsel.urun_adi.lower() == aranan:
                sonuc.append(parsel)

        return sonuc

    def duruma_gore_listele(self, durum):
        if not isinstance(durum, str) or not durum.strip():
            raise ValueError("Durum bilgisi metin olmalidir.")

        aranan = durum.strip().lower()
        return [
            parsel for parsel in self.repository.tumunu_getir()
            if parsel.durum == aranan
        ]

    def toprak_turune_gore_listele(self, toprak_tipi):
        if not isinstance(toprak_tipi, str) or not toprak_tipi.strip():
            raise ValueError("Toprak tipi metin olmalidir.")

        aranan = toprak_tipi.strip().lower()
        return [
            parsel for parsel in self.repository.tumunu_getir()
            if parsel.toprak_tipi.lower() == aranan
        ]

    def bos_parselleri_listele(self):
        return [
            parsel for parsel in self.repository.tumunu_getir()
            if parsel.bos_mu()
        ]

    def hasada_hazir_parselleri_listele(self):
        return [
            parsel for parsel in self.repository.tumunu_getir()
            if parsel.hasada_hazir_mi()
        ]

    def toplam_alan_hesapla(self):
        return sum(parsel.alan_dekar for parsel in self.repository.tumunu_getir())

    def toplam_ekili_alan_hesapla(self):
        ekili_durumlar = ("ekilmis", "buyuyor", "hasada_hazir")
        return sum(
            parsel.alan_dekar for parsel in self.repository.tumunu_getir()
            if parsel.durum in ekili_durumlar
        )

    def toplam_bos_alan_hesapla(self):
        return sum(
            parsel.alan_dekar for parsel in self.repository.tumunu_getir()
            if parsel.bos_mu()
        )

    def toprak_turune_gore_toplam_alan(self, toprak_tipi):
        if not isinstance(toprak_tipi, str) or not toprak_tipi.strip():
            raise ValueError("Toprak tipi metin olmalidir.")

        aranan = toprak_tipi.strip().lower()
        return sum(
            parsel.alan_dekar for parsel in self.repository.tumunu_getir()
            if parsel.toprak_tipi.lower() == aranan
        )

    def urune_gore_toplam_alan(self, urun_adi):
        if not isinstance(urun_adi, str) or not urun_adi.strip():
            raise ValueError("Urun adi metin olmalidir.")

        aranan = urun_adi.strip().lower()
        return sum(
            parsel.alan_dekar for parsel in self.repository.tumunu_getir()
            if parsel.urun_adi is not None and parsel.urun_adi.lower() == aranan
        )

    def doluluk_orani_hesapla(self):
        toplam_alan = self.toplam_alan_hesapla()
        if toplam_alan == 0:
            return 0.0

        ekili_alan = self.toplam_ekili_alan_hesapla()
        return round((ekili_alan / toplam_alan) * 100, 2)

    def genel_rapor_olustur(self):
        tum_parseller = self.repository.tumunu_getir()
        return {
            "toplam_parsel_sayisi": len(tum_parseller),
            "bos_parsel_sayisi": len(self.bos_parselleri_listele()),
            "hasada_hazir_parsel_sayisi": len(self.hasada_hazir_parselleri_listele()),
            "toplam_alan_dekar": self.toplam_alan_hesapla(),
            "ekili_alan_dekar": self.toplam_ekili_alan_hesapla(),
            "bos_alan_dekar": self.toplam_bos_alan_hesapla(),
            "doluluk_orani_yuzde": self.doluluk_orani_hesapla()
        }
