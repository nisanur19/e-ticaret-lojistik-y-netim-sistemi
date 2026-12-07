class ParselRepository:

    def __init__(self):
        self.__parseller = []

    def ekle(self, parsel):
        if parsel is None:
            raise ValueError("Eklenecek parsel bos olamaz.")

        if self.id_ile_bul(parsel.parsel_id) is not None:
            raise ValueError("Bu ID ile kayitli bir parsel zaten mevcut.")

        self.__parseller.append(parsel)
        return parsel

    def sil(self, parsel_id):
        if not isinstance(parsel_id, int) or isinstance(parsel_id, bool) or parsel_id <= 0:
            raise ValueError("Parsel ID pozitif bir tam sayi olmalidir.")

        for indeks, parsel in enumerate(self.__parseller):
            if parsel.parsel_id == parsel_id:
                return self.__parseller.pop(indeks)

        raise ValueError("Silinecek parsel bulunamadi.")

    def guncelle(self, guncel_parsel):
        if guncel_parsel is None:
            raise ValueError("Guncellenecek parsel bos olamaz.")

        for indeks, parsel in enumerate(self.__parseller):
            if parsel.parsel_id == guncel_parsel.parsel_id:
                self.__parseller[indeks] = guncel_parsel
                return guncel_parsel

        raise ValueError("Guncellenecek parsel bulunamadi.")

    def id_ile_bul(self, parsel_id):
        if not isinstance(parsel_id, int) or isinstance(parsel_id, bool) or parsel_id <= 0:
            return None

        for parsel in self.__parseller:
            if parsel.parsel_id == parsel_id:
                return parsel

        return None

    def ada_gore_bul(self, ad):
        if not isinstance(ad, str) or not ad.strip():
            raise ValueError("Aranacak parsel adi metin olmalidir.")

        aranan = ad.strip().lower()
        for parsel in self.__parseller:
            if parsel.ad.lower() == aranan:
                return parsel

        return None

    def tumunu_getir(self):
        return list(self.__parseller)

    def sayac_getir(self):
        return len(self.__parseller)

    def bos_mu(self):
        return len(self.__parseller) == 0

    def duruma_gore_filtrele(self, durum):
        if not isinstance(durum, str) or not durum.strip():
            raise ValueError("Durum bilgisi metin olmalidir.")

        aranan = durum.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.durum == aranan:
                sonuc.append(parsel)

        return sonuc

    def toprak_turune_gore_filtrele(self, toprak_tipi):
        if not isinstance(toprak_tipi, str) or not toprak_tipi.strip():
            raise ValueError("Toprak tipi metin olmalidir.")

        aranan = toprak_tipi.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.toprak_tipi.lower() == aranan:
                sonuc.append(parsel)

        return sonuc

    def parsel_tipine_gore_filtrele(self, parsel_tipi):
        if not isinstance(parsel_tipi, str) or not parsel_tipi.strip():
            raise ValueError("Parsel tipi metin olmalidir.")

        aranan = parsel_tipi.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.parsel_tipini_getir().lower() == aranan:
                sonuc.append(parsel)

        return sonuc

    def urune_gore_filtrele(self, urun_adi):
        if not isinstance(urun_adi, str) or not urun_adi.strip():
            raise ValueError("Urun adi metin olmalidir.")

        aranan = urun_adi.strip().lower()
        sonuc = []

        for parsel in self.__parseller:
            if parsel.urun_adi is not None and parsel.urun_adi.lower() == aranan:
                sonuc.append(parsel)

        return sonuc

    def alan_araligina_gore_filtrele(self, min_alan, max_alan):
        if not isinstance(min_alan, (int, float)) or isinstance(min_alan, bool):
            raise ValueError("Minimum alan sayisal olmalidir.")

        if not isinstance(max_alan, (int, float)) or isinstance(max_alan, bool):
            raise ValueError("Maksimum alan sayisal olmalidir.")

        if min_alan < 0 or max_alan < min_alan:
            raise ValueError("Gecersiz alan araligi.")

        sonuc = []
        for parsel in self.__parseller:
            if min_alan <= parsel.alan_dekar <= max_alan:
                sonuc.append(parsel)

        return sonuc

    def var_mi(self, parsel_id):
        return self.id_ile_bul(parsel_id) is not None

    def temizle(self):
        self.__parseller.clear()
        return True
