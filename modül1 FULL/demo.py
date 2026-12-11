from app.modules.module_1.implementations import (
    StandartUrun,
    KirilabilirUrun,
    SogukZincirUrunu,
)
from app.modules.module_1.repository import DepoRepository
from app.modules.module_1.servis import DepoServisi


# Depo yönetim sistemi Modül 1 için uçtan uca demo senaryolarını çalıştırır
def calistir_detayli_demo():
    print("=" * 60)
    print(" DEPO YÖNETİM SİSTEMİ MODÜL 1 - KAPSAMLI DEMO BAŞLATILIYOR ")
    print("=" * 60)

    repo = DepoRepository()
    servis = DepoServisi(repo)

    # Farklı ürün türlerinden nesneler üretip servise ekler
    print("\n[Aşama 1] Çeşitli ürün nesneleri oluşturuluyor ve ekleniyor...")
    u1 = StandartUrun(
        urun_id="DMS-001",
        stok_kodu="SKU-DEMO-ST1",
        ad="Ofis Sandalyesi",
        miktar=40,
        konum="Depo-A-Raf1",
        paketleme_turu="Güçlendirilmiş Koli",
    )
    u2 = KirilabilirUrun(
        urun_id="DMS-002",
        stok_kodu="SKU-DEMO-FR2",
        ad="Kristal Avize",
        miktar=6,
        konum="Depo-B-Raf4",
        koruma_seviyesi="Maksimum Hassasiyet",
    )
    u3 = SogukZincirUrunu(
        urun_id="DMS-003",
        stok_kodu="SKU-DEMO-CL3",
        ad="Biyolojik Aşı Serumu",
        miktar=15,
        konum="Depo-C-SogukHava",
        saklama_sicakligi=-25.0,
    )

    servis.urun_ekle(u1)
    servis.urun_ekle(u2)
    servis.urun_ekle(u3)
    print(f"-> Başarıyla eklenen toplam ürün çeşidi: {repo.kayit_sayisi()}")

    # Kayıtlı tüm ürünlerin detaylarını ve depolama maliyetlerini yazdırır
    print("\n[Aşama 2] Ürün detayları ve depolama maliyetleri listeleniyor...")
    for urun in repo.tumunu_getir():
        print(f" * {urun.urun_detaylarini_getir()} | Maliyet: {urun.depolama_maliyeti_hesapla()} TL")

    # Stok miktarı artırma, azaltma ve durum güncelleme işlemlerini dener
    print("\n[Aşama 3] Miktar artırma ve azaltma operasyonları gerçekleştiriliyor...")
    servis.miktar_artir("DMS-001", 15)
    print(f"-> Ofis Sandalyesi yeni miktar: {u1.miktar}")

    servis.miktar_azalt("DMS-002", 3)
    u2.stok_durumunu_guncelle()
    print(f"-> Kristal Avize yeni miktar: {u2.miktar} | Durum: {u2.durum}")

    # Seçili ürünün raf lokasyonunu değiştirir
    print("\n[Aşama 4] Raf lokasyon değiştirme operasyonu yapılıyor...")
    servis.rafi_degistir("DMS-003", "Depo-C-SogukHava-Raf2")
    print(f"-> Biyolojik Aşı yeni konumu: {u3.konum}")

    # Kritik stok seviyesindeki ürünleri filtreleyip görüntüler
    print("\n[Aşama 5] Kritik seviyedeki ürünler filtrelenip listeleniyor...")
    kritikler = servis.kritik_urunleri_listele()
    if kritikler:
        for ko in kritikler:
            print(f"!!! Kritik Stok: {ko.ad} (Miktar: {ko.miktar})")
    else:
        print("-> Şu an kritik seviyede ürün bulunmuyor.")

    # SKU koduna göre ürün araması yapar
    print("\n[Aşama 6] SKU kodu ile arama yapılıyor...")
    bulunan_urun = servis.sku_ile_ara("SKU-DEMO-FR2")
    if bulunan_urun:
        print(f"-> Bulunan Ürün Adı: {bulunan_urun.ad} | Konum: {bulunan_urun.konum}")

    # Servis sınıfındaki classmethod ve staticmethod yardımcılarını test eder
    print("\n[Aşama 7] Sınıf (Class) ve Statik (Static) metotlar test ediliyor...")
    ornek_fiyat = DepoServisi.birim_fiyat_hesapla(250.0, 1.8)
    print(f"-> Hesaplanan Birim Fiyat: {ornek_fiyat}")
    print(f"-> Sistem Bilgisi: {DepoServisi.sistem_bilgisi_ver()}")
    print(f"-> Barkod Kontrolü ('DEMO123'): {DepoServisi.barkod_gecerli_mi('DEMO123')}")

    fabrika_servis = DepoServisi.varsayilan_servis_olustur()
    print(f"-> Fabrika Metoduyla Üretilen Servis Durumu: {type(fabrika_servis).__name__}")

    # Depo genel doluluk raporunu oluşturur
    print("\n[Aşama 8] Depo genel doluluk raporu alınıyor...")
    print(f"-> {servis.depo_doluluk_raporu_uret()}")

    # Hatalı giriş ve sınır durumlarında ValueError fırlatılmasını test eder
    print("\n[Aşama 9] Hata yönetimi ve istisnai durum testleri çalıştırılıyor...")
    try:
        servis.miktar_azalt("DMS-001", 9999)
    except ValueError as hata:
        print(f">> Beklenen Hata Yakalandı (Yetersiz Miktar): {hata}")

    try:
        u1.miktar = -50
    except ValueError as hata:
        print(f">> Beklenen Hata Yakalandı (Negatif Miktar): {hata}")

    try:
        servis.rafi_degistir("DMS-001", "")
    except ValueError as hata:
        print(f">> Beklenen Hata Yakalandı (Boş Konum): {hata}")

    # Belirtilen ürünü depodan siler ve kalan kayıt sayısını gösterir
    print("\n[Aşama 10] Ürün silme testi gerçekleştiriliyor...")
    silme_sonucu = servis.urun_sil("DMS-003")
    print(f"-> Biyolojik Aşı silindi mi? {silme_sonucu}")
    print(f"-> Kalan toplam ürün çeşidi: {repo.kayit_sayisi()}")

    print("=" * 60)
    print(" TÜM DEMO SENARYOLARI BAŞARIYLA TAMAMLANDI ")
    print("=" * 60)


if __name__ == "__main__":
    calistir_detayli_demo()