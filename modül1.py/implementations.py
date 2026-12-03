from base import ParselTemeli


class TahilParseli(ParselTemeli):

    def __init__(
        self,
        parsel_id,
        ad,
        alan_dekar,
        toprak_tipi,
        tahil_tipi,
        urun_adi=None,
        durum="bos"
    ):
        super().__init__(
            parsel_id,
            ad,
            alan_dekar,
            toprak_tipi,
            urun_adi,
            durum
        )
        self.tahil_tipi = tahil_tipi

    @property
    def tahil_tipi(self):
        return self.__tahil_tipi

    @tahil_tipi.setter
    def tahil_tipi(self, deger):
        self.__tahil_tipi = self.metin_normallestir(deger)

    def urun_ek(self, urun_adi):
        self.urun_adi = urun_adi
        self.durum_guncelle("ekilmis")
        return f"{self.ad} parseline {urun_adi} ekildi."

    def parsel_tipini_getir(self):
        return "Tahil Parseli"

    def detaylari_getir(self):
        detaylar = self.ortak_bilgileri_getir()
        detaylar["tahil_tipi"] = self.tahil_tipi
        return detaylar


class SebzeParseli(ParselTemeli):

    def __init__(
        self,
        parsel_id,
        ad,
        alan_dekar,
        toprak_tipi,
        sulama_sikligi,
        urun_adi=None,
        durum="bos"
    ):
        super().__init__(
            parsel_id,
            ad,
            alan_dekar,
            toprak_tipi,
            urun_adi,
            durum
        )
        self.sulama_sikligi = sulama_sikligi

    @property
    def sulama_sikligi(self):
        return self.__sulama_sikligi

    @sulama_sikligi.setter
    def sulama_sikligi(self, deger):
        if not isinstance(deger, int) or isinstance(deger, bool):
            raise ValueError("Sulama sikligi tam sayi olmalidir.")

        if deger <= 0:
            raise ValueError("Sulama sikligi sifirdan buyuk olmalidir.")

        self.__sulama_sikligi = deger

    def urun_ek(self, urun_adi):
        self.urun_adi = urun_adi
        self.durum_guncelle("ekilmis")
        return f"{self.ad} parseline {urun_adi} ekildi."

    def parsel_tipini_getir(self):
        return "Sebze Parseli"

    def detaylari_getir(self):
        detaylar = self.ortak_bilgileri_getir()
        detaylar["sulama_sikligi"] = self.sulama_sikligi
        return detaylar


class MeyveBahcesi(ParselTemeli):

    def __init__(
        self,
        parsel_id,
        ad,
        alan_dekar,
        toprak_tipi,
        agac_sayisi,
        urun_adi=None,
        durum="bos"
    ):
        super().__init__(
            parsel_id,
            ad,
            alan_dekar,
            toprak_tipi,
            urun_adi,
            durum
        )
        self.agac_sayisi = agac_sayisi

    @property
    def agac_sayisi(self):
        return self.__agac_sayisi

    @agac_sayisi.setter
    def agac_sayisi(self, deger):
        if not isinstance(deger, int) or isinstance(deger, bool):
            raise ValueError("Agac sayisi tam sayi olmalidir.")

        if deger < 0:
            raise ValueError("Agac sayisi negatif olamaz.")

        self.__agac_sayisi = deger

    def urun_ek(self, urun_adi):
        self.urun_adi = urun_adi
        self.durum_guncelle("ekilmis")
        return f"{self.ad} bahcesine {urun_adi} dikildi."

    def parsel_tipini_getir(self):
        return "Meyve Bahcesi"

    def detaylari_getir(self):
        detaylar = self.ortak_bilgileri_getir()
        detaylar["agac_sayisi"] = self.agac_sayisi
        return detaylar