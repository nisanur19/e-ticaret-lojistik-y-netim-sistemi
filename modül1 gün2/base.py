def alan_dekar_guncelle(self, yeni_alan_dekar):
        if not isinstance(yeni_alan_dekar, (int, float)) or isinstance(yeni_alan_dekar, bool):
            raise ValueError("Alan pozitif bir sayi olmalidir.")

        if yeni_alan_dekar <= 0:
            raise ValueError("Alan sifirdan buyuk olmalidir.")

        self.alan_dekar = float(yeni_alan_dekar)
        return self.alan_dekar

def toprak_tipi_guncelle(self, yeni_toprak_tipi):
        if not isinstance(yeni_toprak_tipi, str):
            raise ValueError("Toprak tipi metin olmalidir.")

        yeni_toprak_tipi = yeni_toprak_tipi.strip()

        if not yeni_toprak_tipi:
            raise ValueError("Toprak tipi bos birakilamaz.")

        self.toprak_tipi = yeni_toprak_tipi
        return self.toprak_tipi

def urun_ata(self, yeni_urun_adi):
        if not isinstance(yeni_urun_adi, str):
            raise ValueError("Urun adi metin olmalidir.")

        yeni_urun_adi = yeni_urun_adi.strip()

        if not yeni_urun_adi:
            raise ValueError("Urun adi bos birakilamaz.")

        if self.durum != "bos":
            raise ValueError("Sadece bos parsellere ekim yapilabilir.")

        self.urun_adi = yeni_urun_adi
        self.durum_guncelle("ekilmis")
        return self.urun_adi

def urun_kaldir(self):
        if self.urun_adi is None:
            raise ValueError("Kaldirilacak urun yok.")

        self.urun_adi = None
        self.durum_guncelle("bos")
        return True

def metrekare_alan_getir(self):
        return self.alan_dekar * 1000

def hektar_alan_getir(self):
        return self.alan_dekar / 10

def bos_mu(self):
        return self.durum == "bos"

def ekilmis_mi(self):
        return self.durum == "ekilmis"

def buyuyor_mu(self):
        return self.durum == "buyuyor"

def hasada_hazir_mi(self):
        return self.durum == "hasada_hazir"

def ekilebilir_mi(self):
        return self.durum == "bos" and self.urun_adi is None

def buyuyor_olarak_isaretle(self):
        if self.durum != "ekilmis":
            raise ValueError("Sadece ekilmis parseller buyuyor olarak isaretlenebilir.")

        self.durum_guncelle("buyuyor")
        return self.durum

def hasada_hazir_olarak_isaretle(self):
        if self.durum != "buyuyor":
            raise ValueError("Sadece buyuyen parseller hasada hazir olabilir.")

        self.durum_guncelle("hasada_hazir")
        return self.durum

def parsel_ozeti_getir(self):
        return {
            "parsel_id": self.parsel_id,
            "ad": self.ad,
            "alan_dekar": self.alan_dekar,
            "alan_metrekare": self.metrekare_alan_getir(),
            "alan_hektar": self.hektar_alan_getir(),
            "toprak_tipi": self.toprak_tipi,
            "urun_adi": self.urun_adi,
            "durum": self.durum,
            "parsel_tipi": self.parsel_tipini_getir()
        }
