from datetime import datetime

from models.dogrulama import ayni_plaka
from models.gecmis_kaydi import GecmisKaydi
from models.zaman import zaman_coz, zaman_metni

ARAC_TURLERI = ["Otomobil", "Motosiklet", "Kamyonet", "Kamyon"]


class Arac:
    DURUM = "Park Halinde"

    def __init__(self, plaka, arac_sahibi, arac_turu, park_yeri, giris_saati=None):
        self.plaka = plaka
        self.arac_sahibi = arac_sahibi
        self.arac_turu = arac_turu
        self.park_yeri = park_yeri
        self.giris_saati = giris_saati or datetime.now().replace(microsecond=0)

    def plakasi(self, plaka):
        return ayni_plaka(self.plaka, plaka)

    def cikis_kaydi(self, cikis_saati, ucret):
        return GecmisKaydi(self.plaka, self.arac_sahibi, self.arac_turu, self.park_yeri,
                           self.giris_saati, cikis_saati, ucret)

    def belge(self):
        return {"plaka": self.plaka, "arac_sahibi": self.arac_sahibi, "arac_turu": self.arac_turu,
                "park_yeri": self.park_yeri, "giris_saati": zaman_metni(self.giris_saati),
                "durum": self.DURUM}

    @classmethod
    def belgeden(cls, belge):
        return cls(belge["plaka"], belge.get("arac_sahibi", ""), belge.get("arac_turu", ""),
                   belge.get("park_yeri", ""), zaman_coz(belge.get("giris_saati")))
