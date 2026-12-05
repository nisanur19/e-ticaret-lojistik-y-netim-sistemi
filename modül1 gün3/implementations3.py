from base import ParselTemeli
class SeraParseli(ParselTemeli):

 def __init__(
  self,
  parsel_id,
  ad,
  alan_dekar,
  toprak_tipi,
  sera_sicakligi,
  urun_adi=None,
  durum="bos",
  ):
  super().__init__(
  parsel_id=parsel_id,
  ad=ad,
  alan_dekar= alan_dekar,
  toprak_tipi=toprak_tipi,
  urun_adi=urun_adi,
  durum=durum,
  )
  self.sera_sicakligi = sera_sicakligi

@property
def sera_sicakligi(self):
 return self.__sera_sicakligi

@sera_sicakligi.setter
def sera_sicakligi(self, deger):
 if not isinstance(deger, (int, float)) or isinstance(deger, bool):
  raise ValueError("Sera sicakligi sayisal olmalidir.")
 if deger < -50 or deger > 60:
  raise ValueError("Sera sicakligi gecerli bir aralika olmalidir.")
 self.__sera_sicakligi = float(deger)

def sera_detaylarini_getir(self):
 detaylar = self.ortak_bilgileri_getir()
 detaylar["sera_sicakligi"] = self.sera_sicakligi
 return detaylar

def sicaklik_guncelle(self, yeni_sicaklik):
 self.sera_sicakligi = yeni_sicaklik
 return self.sera_sicakligi

def isitma_gerekli_mi(self):
 return self.sera_sicakligi < 15.0

def havalandirma_gerekli_mi(self):
 return self.sera_sicakligi > 30.0

def parsel_tipini_getir(self):
 return "Sera Parseli"