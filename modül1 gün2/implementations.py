class TahilParseli:

    def tahil_detaylarini_getir(self):
        return {
            "parsel_id": self.parsel_id,
            "parsel_adi": self.ad,
            "tahil_tipi": self.tahil_tipi,
            "alan_dekar": self.alan_dekar,
            "urun_adi": self.urun_adi,
            "durum": self.durum
        }

    def tohum_ihtiyaci_hesapla(self, dekar_basi_tohum_miktari):
        if not isinstance(dekar_basi_tohum_miktari, (int, float)) or isinstance(dekar_basi_tohum_miktari, bool):
            raise ValueError("Tohum miktari pozitif bir sayi olmalidir.")

        if dekar_basi_tohum_miktari <= 0:
            raise ValueError("Tohum miktari sifirdan buyuk olmalidir.")

        return self.alan_dekar * dekar_basi_tohum_miktari

    def tahil_tipi_guncelle(self, yeni_tahil_tipi):
        if not isinstance(yeni_tahil_tipi, str):
            raise ValueError("Tahil tipi metin olmalidir.")

        yeni_tahil_tipi = yeni_tahil_tipi.strip()

        if not yeni_tahil_tipi:
            raise ValueError("Tahil tipi bos birakilamaz.")

        self.tahil_tipi = yeni_tahil_tipi
        return self.tahil_tipi


class SebzeParseli:

    def sebze_detaylarini_getir(self):
        return {
            "parsel_id": self.parsel_id,
            "parsel_adi": self.ad,
            "sulama_sikligi": self.sulama_sikligi,
            "alan_dekar": self.alan_dekar,
            "urun_adi": self.urun_adi,
            "durum": self.durum
        }

    def haftalik_sulama_hesapla(self):
        if not isinstance(self.sulama_sikligi, int) or isinstance(self.sulama_sikligi, bool):
            raise ValueError("Sulama sikligi tam sayi olmalidir.")

        if self.sulama_sikligi <= 0:
            raise ValueError("Sulama sikligi sifirdan buyuk olmalidir.")

        return self.sulama_sikligi * 7

    def sulama_sikligi_guncelle(self, yeni_siklik):
        if not isinstance(yeni_siklik, int) or isinstance(yeni_siklik, bool):
            raise ValueError("Sulama sikligi tam sayi olmalidir.")

        if yeni_siklik <= 0:
            raise ValueError("Sulama sikligi sifirdan buyuk olmalidir.")

        self.sulama_sikligi = yeni_siklik
        return self.sulama_sikligi


class MeyveBahcesi:

    def meyve_bahcesi_detaylarini_getir(self):
        return {
            "parsel_id": self.parsel_id,
            "parsel_adi": self.ad,
            "agac_sayisi": self.agac_sayisi,
            "alan_dekar": self.alan_dekar,
            "urun_adi": self.urun_adi,
            "durum": self.durum
        }

    def agac_yogunlugu_hesapla(self):
        if self.alan_dekar <= 0:
            raise ValueError("Alan sifirdan buyuk olmalidir.")

        return self.agac_sayisi / self.alan_dekar

    def agac_sayisi_guncelle(self, yeni_agac_sayisi):
        if not isinstance(yeni_agac_sayisi, int) or isinstance(yeni_agac_sayisi, bool):
            raise ValueError("Agac sayisi tam sayi olmalidir.")

        if yeni_agac_sayisi < 0:
            raise ValueError("Agac sayisi negatif olamaz.")

        self.agac_sayisi = yeni_agac_sayisi
        return self.agac_sayisi

    def agac_ekle(self, miktar):
        if not isinstance(miktar, int) or isinstance(miktar, bool):
            raise ValueError("Miktar tam sayi olmalidir.")

        if miktar <= 0:
            raise ValueError("Miktar sifirdan buyuk olmalidir.")

        self.agac_sayisi += miktar
        return self.agac_sayisi

    def agac_kaldir(self, miktar):
        if not isinstance(miktar, int) or isinstance(miktar, bool):
            raise ValueError("Miktar tam sayi olmalidir.")

        if miktar <= 0:
            raise ValueError("Miktar sifirdan buyuk olmalidir.")

        if miktar > self.agac_sayisi:
            raise ValueError("Yeterli sayida agac yok.")

        self.agac_sayisi -= miktar
        return self.agac_sayisi
