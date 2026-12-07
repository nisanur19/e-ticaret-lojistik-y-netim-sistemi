from abc import ABC, abstractmethod
class DepoUrunTaban(ABC):

  def __init__(
    self,
    urun_id: str,
    stok_kodu: str,
    ad: str,
    miktar: int,
    konum: str,
    durum: str = "in_stock",
    ):
    self._urun_id = urun_id
    self._stok_kodu = stok_kodu
    self._ad = ad
    self._miktar = miktar
    self._konum = konum
    self._durum = durum

  @property
  def urun_id(self) -> str:
    return self._urun_id

  @urun_id.setter
  def urun_id(self, deger: str) -> None:
    if not deger:
      raise ValueError("Ürün ID alanı boş bırakılamaz.")
    self._urun_id = deger

  @property
  def stok_kodu(self) -> str:
    return self._stok_kodu

  @stok_kodu.setter
  def stok_kodu(self, deger: str) -> None:
    if not deger:
      raise ValueError("Stok kodu boş bırakılamaz.")
    self._stok_kodu = deger

  @property
  def ad(self) -> str:
    return self._ad

  @ad.setter
  def ad(self, deger: str) -> None:
    if not deger:
      raise ValueError("Ürün adı boş bırakılamaz.")
    self._ad = deger

  @property
  def miktar(self) -> int:
    return self._miktar

  @miktar.setter
  def miktar(self, deger: int) -> None:
    if deger < 0:
      raise ValueError("Ürün miktarı negatif olamaz.")
    self._miktar = deger

  @property
  def konum(self) -> str:
    return self._konum

  @konum.setter
  def konum(self, deger: str) -> None:
    if not deger:
      raise ValueError("Raf konumu boş bırakılamaz.")
    self._konum = deger

  @property
  def durum(self) -> str:
    return self._durum

  @durum.setter
  def durum(self, deger: str) -> None:
    gecerli_durumlar = ["in_stock", "low_stock", "out_of_stock"]
    if deger not in gecerli_durumlar:
      raise ValueError("Geçersiz stok durumu.")
    self._durum = deger

  @abstractmethod
  def urun_detaylarini_getir(self) -> str:
    pass

  @abstractmethod
  def depolama_maliyeti_hesapla(self) -> float:
    pass

  @abstractmethod
  def stok_durumunu_guncelle(self) -> None:
    pass

  @abstractmethod
  def veri_dogrula(self) -> bool:
    pass

  def __str__(self) -> str:
    return (
      f"ID: {self._urun_id} | SKU: {self._stok_kodu} | Ad: {self._ad} |"
      f" Miktar: {self._miktar} | Konum: {self._konum} | Durum: {self._durum}"
      )

  def __repr__(self) -> str:
    return (
      f"{self.__class__.__name__}(urun_id='{self._urun_id}',"
      f" stok_kodu='{self._stok_kodu}', ad='{self._ad}',"
      f" miktar={self._miktar}, konum='{self._konum}',"
      f" durum='{self._durum}')"
    )

  def __eq__(self, diger) -> object:
    if not isinstance(diger, DepoUrunTaban):
      return False
    return self._urun_id == diger.urun_id and self._stok_kodu == diger.stok_kodu
