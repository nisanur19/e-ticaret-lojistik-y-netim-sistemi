# E-Ticaret Lojistik Yönetim Sistemi

Bu proje; depo ve sipariş süreçlerini nesne yönelimli programlama (OOP) prensipleriyle yönetmek için geliştirilmiş modüler bir Python uygulamasıdır.

## Ekip ve Modüller
- **Modül 1 (Depo Yönetim Modülü):** Ürünlerin depoya eklenmesi, stok miktarlarının yönetimi, raf düzeni ve depo işlemleri (`modul1`)
- **Modül 2 (Sipariş Yönetim Modülü):** Müşteri siparişlerinin alınması, tutar hesabı ve sipariş durumlarının yönetimi (`modul2`):
  - **Sipariş Sınıfları:** `StandartSiparis`, `EkspresSiparis`, `KurumsalSiparis`, `HediyelikSiparis`, `MagazadanTeslimSiparis`, `KapidaOdeme`, `AbonelikSiparisi`, `OnSiparis`, `TaksitliSiparis`
  - **Depo ve Servis Katmanı:** `SiparisDeposu`, `SiparisServisi`, `KuponYoneticisi`, `IadeYoneticisi`

## Klasör Yapısı
- `modul1/`: Depo modülüne ait temel sınıf, alt sınıflar, repository, servis, demo ve test dosyaları
- `modul2/`: Sipariş modülüne ait `base.py`, `implementations.py`, `repository.py`, `demo.py` ve `test.py` dosyaları
- `main.py`: Modüller arası entegrasyon senaryosunu çalıştıran ana giriş dosyası
- `README.md`: Proje bilgileri, gereksinimler ve çalıştırma adımları

## Bağımlılıklar
- **Python 3.10+** (önerilen)
- Standart Python kütüphaneleri kullanılır (`abc`, `datetime`, `typing`, `unittest` vb.). Harici pip paketi gerekmez.

## Çalıştırma ve Testler
Proje kök dizinindeyken terminalde aşağıdaki komutları çalıştırabilirsiniz:

- **Modüller arası entegrasyon senaryosu:**
  ```bash
  python main.py
  ```

- **Modül 2 demo senaryosu:**
  ```bash
  python modul2/demo.py
  ```

- **Modül 2 birim testleri:**
  ```bash
  python -m unittest modul2/test.py
  ```
