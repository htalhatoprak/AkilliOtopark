# Akıllı Otopark Yönetim Sistemi

Görsel Programlama dersi dönem projesi (2026-2027 Güz).

**Hazırlayan:** Ad Soyad: Hüseyin Talha Toprak - Öğrenci No: 202513211012

Bir otopark görevlisinin günlük işlerini
tek programda toplar: araç giriş ve çıkışı, ücret hesabı, park yeri takibi, rezervasyon,
abonelik ve gelir raporları.

## Kurulum

Gerekenler: Python 3.10 veya üstü, MongoDB Community Server (`localhost:27017` adresinde çalışır durumda).

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Veritabanı ve koleksiyonlar ilk açılışta kendiliğinden oluşur, ayrıca kurulum gerekmez.
Bağlantı adresi `database/mongo_baglanti.py` içindedir, veritabanı adı `akilli_otopark`.

### Örnek veri

Veritabanı boşken program ilk açılışta örnek kayıt yüklenip yüklenmeyeceğini sorar. "Evet" seçilirse
7 abone, 12 içerideki araç, 2 rezervasyon ve son 30 güne ait yaklaşık 90 geçmiş kaydı eklenir.
Bütün isim, telefon ve plakalar uydurmadır. Baştan başlamak için MongoDB Compass'tan
`akilli_otopark` veritabanı silinebilir (bütün kayıtlar gider).

## Ekranlar

| Ekran | Ne yapılır |
|---|---|
| Ana Sayfa | Doluluk özeti, son 10 işlem, bitmek üzere olan abonelik uyarısı |
| Canlı Park Alanı | 60 yerin renkli planı, rezervasyon, boş/dolu/rezerve filtresi, dolu yerde araç, süre ve anlık ücret |
| Abone Yönetimi | Abone ekleme, listeleme, güncelleme, yenileme, silme, arama ve ödeme geçmişi |
| Araç Giriş / Çıkış | Giriş (abone adı plakadan gelir), bilgi düzenleme, içeride arama, ücretli çıkış |
| Raporlama | Özet kutuları, 3 grafik, Excel ve PDF'e aktarma |
| Araç Geçmişi | Plaka, araç sahibi ve çıkış tarihine göre filtreleme, sıralama, detay |
| Ayarlar | İşletme bilgileri (raporlara yazılır), ücret ve abonelik tarifeleri, tema, açılış ekranı |

## İş kuralları

- **Park ücreti:** İlk saat ve sonraki her saat ayrı ücretlidir. Her 24 saatlik dönem günlük üst
  sınırla sınırlanır. Sonuç, araç türü katsayısıyla çarpılır.
- **Abonelik:** Abonelik günleri ücretsizdir, yalnızca abonelik dışında kalan süre ücretlendirilir.
  Bitiş tarihi seçilen türden hesaplanır. Uzatma, ödeme alınarak "Yenile" ile yapılır.
- **Park yeri:** Bir yere tek araç, bir plakaya tek kayıt düşer. Rezerve yere yalnızca o plaka girebilir.
- **Uyarı:** Bitmesine 7 gün veya daha az kalan abonelikler ana sayfada görünür.

## Dosya yapısı

| Klasör | İçerik |
|---|---|
| `main.py` | Ana pencere, ekranların oluşturulması ve menü |
| `models/` | Veri sınıfları (`Arac`, `Abone`, `AbonelikOdemesi`, `ParkYeri`, `GecmisKaydi`) ve kurallar (`UcretHesaplayici`, `Rapor`, doğrulama) |
| `database/` | MongoDB bağlantısı, kayıt işlemleri (`depolar.py`), açılış kontrolü (`onarim.py`), örnek veri |
| `controllers/` | Ekrandaki düğmeleri model ve veritabanı işlemlerine bağlayan sınıflar |
| `raporlama/` | Grafikler, Excel ve PDF çıktısı |
| `tests/` | İş kurallarının otomatik testleri |
| `ui/` | Qt Designer `.ui` dosyaları, bunlardan üretilen `.py` dosyaları, tema, mesajlar ve ikonlar |

`ui/ana_ekran.py`, `park_alani.py`, `aboneler.py`, `araclar.py`, `arac_duzenle.py`, `odeme_gecmisi.py`, `raporlar.py`,
`gecmis.py` ve `ayarlar.py` elle değiştirilmez. Tasarım Qt Designer'da değiştirildikten sonra
yeniden üretilir: `pyuic5 ui/araclar.ui -o ui/araclar.py`

## Testler

Ücret, abonelik, doğrulama ve rapor kuralları test edilir. MongoDB'nin açık olması gerekmez.

```bash
python -m unittest
```

## Kullanılan kütüphaneler

- **PyQt5:** arayüz
- **pymongo:** MongoDB bağlantısı
- **matplotlib:** grafikler ve PDF raporu
- **openpyxl:** Excel raporu

Harici API kullanılmaz.
