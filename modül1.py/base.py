from abc import ABC, abstractmethod


class ParselTemeli(ABC):

    IZINLI_DURUMLAR = (
        "bos",
        "ekilmis",
        "buyuyor",
        "hasada_hazir"
    )

    def __init__(
        self,
        parsel_id: int,
        ad: str,
        alan_dekar: float,
        toprak_tipi: str,
        urun_adi: str = None,
        durum: str = "bos"
    ):
        if not isinstance(parsel_id, int) or isinstance(parsel_id, bool) or parsel_id <= 0:
            raise ValueError("Parsel ID pozitif bir tam say i olmalidir.".replace(" i ", "i "))

        self.__parsel_id = parsel_id
        self.ad = ad
        self.alan_dekar = alan_dekar
        self.toprak_tipi = toprak_tipi
        self.urun_adi = urun_adi
        self.durum = durum

    @staticmethod
    def alan_dogrula(deger):
        if not isinstance(deger, (int, float)) or isinstance(deger, bool):
            raise ValueError("Parsel alani sayisal olmalidir.")

        if deger <= 0:
            raise ValueError("Parsel alani sifirdan buyuk olmalidir.")

        return float(deger)

    @staticmethod
    def metin_normallestir(deger):
        if not isinstance(deger, str):
            raise ValueError("Deger metin olmalidir.")

        deger = deger.strip()

        if not deger:
            raise ValueError("Bu alan bos birakilamaz.")

        return deger

    @classmethod
    def izinli_durumlari_getir(cls):
        return cls.IZINLI_DURUMLAR

    @classmethod
    def durum_gecerli_mi(cls, durum):
        return isinstance(durum, str) and durum in cls.IZINLI_DURUMLAR

    @property
    def parsel_id(self):
        return self.__parsel_id

    @property
    def ad(self):
        return self.__ad

    @ad.setter
    def ad(self, deger):
        self.__ad = self.metin_normallestir(deger)

    @property
    def alan_dekar(self):
        return self.__alan_dekar

    @alan_dekar.setter
    def alan_dekar(self, deger):
        self.__alan_dekar = self.alan_dogrula(deger)

    @property
    def toprak_tipi(self):
        return self.__toprak_tipi

    @toprak_tipi.setter
    def toprak_tipi(self, deger):
        self.__toprak_tipi = self.metin_normallestir(deger)

    @property
    def urun_adi(self):
        return self.__urun_adi

    @urun_adi.setter
    def urun_adi(self, deger):
        if deger is not None:
            deger = self.metin_normallestir(deger)

        self.__urun_adi = deger

    @property
    def durum(self):
        return self.__durum

    @durum.setter
    def durum(self, deger):
        if not self.durum_gecerli_mi(deger):
            raise ValueError("Gecersiz parsel durumu.")

        self.__durum = deger

    def durum_guncelle(self, yeni_durum):
        self.durum = yeni_durum
        return self.durum

    def ortak_bilgileri_getir(self):
        return {
            "parsel_id": self.parsel_id,
            "ad": self.ad,
            "alan_dekar": self.alan_dekar,
            "toprak_tipi": self.toprak_tipi,
            "urun_adi": self.urun_adi,
            "durum": self.durum
        }

    @abstractmethod
    def urun_ek(self, urun_adi):
        pass

    @abstractmethod
    def parsel_tipini_getir(self):
        pass