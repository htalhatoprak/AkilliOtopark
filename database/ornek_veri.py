import random
from datetime import date, datetime, time, timedelta

from database.depolar import (abone_deposu, arac_deposu, gecmis_deposu, islem_deposu,
                              odeme_deposu, park_yeri_deposu)
from database.mongo_baglanti import mongodb
from models.abone import ABONELIK_AYLARI, Abone, AbonelikOdemesi, ay_ekle
from models.arac import Arac
from models.ayarlar import VARSAYILAN, abonelik_tarifesi
from models.park_yeri import ParkYeri
from models.ucret_hesaplayici import UcretHesaplayici
from models.zaman import zaman_metni

ISIMLER = ["Ahmet Örnek", "Ayşe Deneme", "Mehmet Örnek", "Zeynep Deneme", "Can Örnek", "Elif Deneme",
           "Burak Örnek", "Selin Deneme", "İlhan Örnek", "Şule Deneme", "Özgür Örnek", "Çağla Deneme"]
GIRIS_SAATLERI = [7, 8, 8, 8, 9, 9, 9, 10, 11, 12, 13, 14, 15, 16, 17, 17, 18, 18, 19, 20]
TURLER = ["Otomobil"] * 6 + ["Motosiklet", "Motosiklet", "Kamyonet", "Kamyon"]


def sorulsun_mu():
    if mongodb.ayarlar.find_one({"_id": "ornek_veri"}):
        return False
    return not any(k.find_one() for k in (mongodb.araclar, mongodb.gecmis, mongodb.aboneler,
                                          mongodb.park_yerleri, mongodb.islemler))


def soruldu_isaretle():
    mongodb.ayarlar.replace_one({"_id": "ornek_veri"}, {"_id": "ornek_veri"}, upsert=True)


def _plaka(rastgele, no):
    il = rastgele.choice(["06", "16", "34", "35"])
    harfler = "".join(rastgele.choice("ABCDEFGHKLMNPRSTUVYZ") for _ in range(3))
    return f"{il} {harfler} {100 + no}"


def yukle():
    rastgele = random.Random(2026)
    bugun, simdi = date.today(), datetime.now().replace(microsecond=0)
    hesaplayici = UcretHesaplayici(VARSAYILAN)

    aboneler = []
    for no, (tur, kalan) in enumerate([("Aylık", 3), ("Aylık", 6), ("Aylık", 20), ("3 Aylık", 45),
                                       ("6 Aylık", 100), ("Yıllık", 250), ("Aylık", -5)]):
        bitis = bugun + timedelta(days=kalan)
        baslangic = ay_ekle(bitis, -ABONELIK_AYLARI[tur])
        abone = Abone(ISIMLER[no], f"0500000000{no}", _plaka(rastgele, no), tur, baslangic, bitis)
        aboneler.append(abone)
        abone_deposu.guncelle(abone.plaka, abone)
        odeme = AbonelikOdemesi(abone.plaka, abone.ad_soyad, tur, abonelik_tarifesi({}, tur), baslangic)
        odeme_deposu.koleksiyon.insert_one(odeme.belge())

    kayitlar = []
    for no in range(90):
        giris = datetime.combine(bugun - timedelta(days=29 - no // 3 if no < 87 else 1),
                                 time(rastgele.choice(GIRIS_SAATLERI), rastgele.randrange(60)))
        cikis = giris + timedelta(minutes=rastgele.choice([40, 75, 130, 200, 310, 480, 600]))
        if no == 40:
            cikis = giris + timedelta(hours=30)
        if cikis >= simdi:
            continue
        abone = aboneler[no % len(aboneler)] if no % 6 == 0 else None
        arac = Arac(abone.plaka if abone else _plaka(rastgele, 100 + no),
                    abone.ad_soyad if abone else rastgele.choice(ISIMLER),
                    "Otomobil" if abone else rastgele.choice(TURLER), f"P{21 + no % 40}", giris)
        ucret = hesaplayici.cikis_ucreti(arac, aboneler, cikis)[0]
        kayitlar.append(arac.cikis_kaydi(cikis, ucret))
    kayitlar.sort(key=lambda k: k.cikis_saati)
    for kayit in kayitlar:
        gecmis_deposu.kaydet(kayit)

    araclar = []
    for no in range(12):
        abone = aboneler[no] if no < 3 else None
        arac = Arac(abone.plaka if abone else _plaka(rastgele, 300 + no),
                    abone.ad_soyad if abone else rastgele.choice(ISIMLER),
                    "Otomobil" if abone else rastgele.choice(TURLER), f"P{no + 1}",
                    simdi - timedelta(minutes=600 - 50 * no))
        araclar.append(arac)
        arac_deposu.ekle(arac)
        park_yeri_deposu.kaydet(ParkYeri(arac.park_yeri, ParkYeri.DOLU))
    for no in range(2):
        park_yeri_deposu.kaydet(ParkYeri(f"P{15 + no}", ParkYeri.REZERVE,
                                         _plaka(rastgele, 400 + no), ISIMLER[8 + no]))

    islemler = [(k.cikis_saati, [k.plaka, "Çıkış", zaman_metni(k.giris_saati), zaman_metni(k.cikis_saati),
                                 str(k.ucret)]) for k in kayitlar[-5:]]
    islemler += [(a.giris_saati, [a.plaka, "Giriş", zaman_metni(a.giris_saati), "-", "-"]) for a in araclar]
    for _, bilgiler in sorted(islemler, key=lambda i: i[0]):
        islem_deposu.ekle(bilgiler)
