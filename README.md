# PDF Ayrıştırıcı (GUI)

Bu Python uygulaması, PDF dosyalarındaki belirli sayfa aralığını yeni bir PDF olarak ayırmanızı sağlar. Tüm işlemler kullanıcı dostu bir pencere (GUI) üzerinden yapılır.

## Özellikler
- PDF dosyasını pencere üzerinden seçme
- Başlangıç ve bitiş sayfası giriş kutuları
- PDF'yi ayırma işlemi tek tıkla
- Sonuç ve hata mesajları pencere üzerinden
- "İndir" butonu ile çıktı dosyasını istediğiniz klasöre kolayca kaydetme
- Orijinal dosya bozulmaz

## Kurulum
1. Python 3.7 veya üzeri yüklü olmalı
2. Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

> Not: Tkinter, Python'un standart kütüphanesidir. Ekstra kurulum gerekmez.

## Kullanım

```bash
python pdf_ayristirici.py
```

Açılan pencerede:
- "PDF Seç" ile dosyanızı seçin
- Başlangıç ve bitiş sayfası girin
- "PDF'yi Ayır" butonuna tıklayın
- İşlem başarılıysa "İndir" butonu ile dosyayı istediğiniz yere kaydedin

## Çıktı
- Varsayılan olarak, çıktı dosyası uygulamanın olduğu klasöre kaydedilir (örn: `ayiklanmis_sayfalar_2_6.pdf`)
- "İndir" butonu ile farklı bir klasöre kopyalayabilirsiniz

## Lisans
MIT 

## İletişim
- ai@iletisim.gov.tr
- demirmuhammedesat@gmail.com