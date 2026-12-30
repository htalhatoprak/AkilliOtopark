import calendar
from datetime import date

from models.dogrulama import ayni_plaka
from models.zaman import tarih_coz

ABONELIK_AYLARI = {"Aylık": 1, "3 Aylık": 3, "6 Aylık": 6, "Yıllık": 12}


def ay_ekle(tarih, ay, gun=None):
    yil, sira = divmod(tarih.month - 1 + ay, 12)
    yil, sira = tarih.year + yil, sira + 1
    return date(yil, sira, min(gun or tarih.day, calendar.monthrange(yil, sira)[1]))


class Abone:
    UYARI_GUNU = 7

    def __init__(self, ad_soyad, telefon, plaka, abonelik_turu, baslangic, bitis=None, onceki_donemler=None):
        self.ad_soyad = ad_soyad
        self.telefon = telefon
        self.plaka = plaka
        self.abonelik_turu = abonelik_turu
        self.baslangic = baslangic
        self.bitis = bitis or ay_ekle(baslangic, ABONELIK_AYLARI[abonelik_turu])
        self.onceki_donemler = onceki_donemler or []

    def plakasi(self, plaka):
        return ayni_plaka(self.plaka, plaka)

    def aktif_mi(self, tarih=None):
        return self.baslangic <= (tarih or date.today()) <= self.bitis

    @property
    def durum(self):
        return "Aktif" if self.aktif_mi() else "Pasif"

    @property
    def kalan_gun(self):
        return (self.bitis - date.today()).days

    @property
    def bitmek_uzere(self):
        return self.aktif_mi() and self.kalan_gun <= self.UYARI_GUNU

    @property
    def donemler(self):
        return self.onceki_donemler + [(self.baslangic, self.bitis)]

    def donemde_mi(self, tarih):
        return any(baslangic <= tarih <= bitis for baslangic, bitis in self.donemler)

    @property
    def yenileme_gunu(self):
        ay_sonu = calendar.monthrange(self.bitis.year, self.bitis.month)[1]
        return max(self.baslangic.day, self.bitis.day) if self.bitis.day == ay_sonu else self.bitis.day

    def yenilenmis(self, abonelik_turu):
        bugun = date.today()
        baslangic, uzatma_gunu, onceki = self.baslangic, self.bitis, self.onceki_donemler
        gun = self.yenileme_gunu
        if self.bitis < bugun:
            onceki = onceki + [(self.baslangic, self.bitis)]
            baslangic = uzatma_gunu = bugun
            gun = bugun.day
        return Abone(self.ad_soyad, self.telefon, self.plaka, abonelik_turu, baslangic,
                     ay_ekle(uzatma_gunu, ABONELIK_AYLARI[abonelik_turu], gun), onceki)

    def belge(self):
        return {"ad_soyad": self.ad_soyad, "telefon": self.telefon, "plaka": self.plaka,
                "abonelik_turu": self.abonelik_turu, "baslangic": str(self.baslangic),
                "bitis": str(self.bitis), "durum": self.durum,
                "onceki_donemler": [[str(b), str(s)] for b, s in self.onceki_donemler]}

    @classmethod
    def belgeden(cls, belge):
        return cls(belge.get("ad_soyad", ""), belge.get("telefon", ""), belge["plaka"],
                   belge.get("abonelik_turu", ""), tarih_coz(belge.get("baslangic")),
                   tarih_coz(belge.get("bitis")),
                   [(tarih_coz(b), tarih_coz(s)) for b, s in belge.get("onceki_donemler", [])])


class AbonelikOdemesi:
    def __init__(self, plaka, ad_soyad, abonelik_turu, tutar, tarih=None):
        self.plaka = plaka
        self.ad_soyad = ad_soyad
        self.abonelik_turu = abonelik_turu
        self.tutar = float(tutar)
        self.tarih = tarih or date.today()

    def belge(self):
        return {"plaka": self.plaka, "ad_soyad": self.ad_soyad, "abonelik_turu": self.abonelik_turu,
                "tutar": self.tutar, "tarih": str(self.tarih)}

    @classmethod
    def belgeden(cls, belge):
        return cls(belge.get("plaka", ""), belge.get("ad_soyad", ""), belge.get("abonelik_turu", ""),
                   belge.get("tutar", 0), tarih_coz(belge.get("tarih")))
