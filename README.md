# live-crypto-chart
Python ile API üzerinden gerçek zamanlı kripto verisi çekme, CSV’ye kaydetme ve animasyonlu çizgi grafik oluşturma.
Canlı Kripto Fiyat Grafiği (BTC & ETH)
Genel Bakış

Bu Python projesi, Bitcoin (BTC) ve Ethereum (ETH) fiyatlarını gerçek zamanlı olarak CoinGecko API’den çekerek canlı animasyonlu çizgi grafik ile görselleştirir.

## Özellikler
CoinGecko API üzerinden gerçek zamanlı BTC ve ETH fiyatları,

Her 5 saniyede güncellenen animasyonlu çizgi grafik,

Son 10 veri noktasını gösterir,

Her veri noktasının üstünde fiyat etiketi bulunur,

Zaman ekseni düzgün formatlanmış ve grid ile okunabilir,

Renkler: BTC turuncu, ETH mor renkle gösterilir

## Kullanılan Teknolojiler
| Teknoloji  | Kullanım Amacı                      |
| ---------- | ----------------------------------- |
| Python 3.x | Programlama dili                    |
| requests   | API üzerinden veri çekmek           |
| csv        | Tarihsel fiyat verilerini saklamak  |
| matplotlib | Canlı animasyonlu grafik oluşturmak |


## Kurulum ve Çalıştırma
## Gerekli kütüphaneleri yükleyin:
pip install requests matplotlib

## Python dosyasını çalıştırın:
python main.py (kendi proje dosyanızı)

--> Program her 5 saniyede bir veri çeker ve grafiği günceller.

--> Son 10 veri noktası gösterilir ve fiyat değerleri üstlerinde yazılıdır.

## Notlar
Eğer data.csv yoksa, program otomatik oluşturur.
Proje, veri çekme, işleme ve görselleştirme işlemlerini canlı ve otomatik olarak gösterir.
İleri seviye geliştirmeler eklenebilir:
Fiyat artış/azalışına göre gradient renkli çizgi
Daha kısa güncelleme aralıkları
Son veri noktasının dinamik vurgulanması
