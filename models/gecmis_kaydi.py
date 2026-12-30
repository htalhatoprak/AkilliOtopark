from models.zaman import sure_metni, zaman_coz, zaman_metni


class GecmisKaydi:
    def __init__(self, plaka, arac_sahibi, arac_turu, park_yeri, giris_saati, cikis_saati, ucret):
        self.plaka = plaka
        self.arac_sahibi = arac_sahibi
        self.arac_turu = arac_turu
        self.park_yeri = park_yeri
        self.giris_saati = giris_saati
        self.cikis_saati = cikis_saati
        self.ucret = float(ucret)

    @property
    def sure_saniye(self):
        return max((self.cikis_saati - self.giris_saati).total_seconds(), 0)

    @property
    def park_suresi(self):
        return sure_metni(self.sure_saniye)

    def belge(self):
        return {"plaka": self.plaka, "arac_sahibi": self.arac_sahibi, "arac_turu": self.arac_turu,
                "park_yeri": self.park_yeri, "giris_saati": zaman_metni(self.giris_saati),
                "cikis_saati": zaman_metni(self.cikis_saati), "park_suresi": self.park_suresi,
                "ucret": self.ucret}

    @classmethod
    def belgeden(cls, belge):
        return cls(belge["plaka"], belge.get("arac_sahibi", ""), belge.get("arac_turu", ""),
                   belge.get("park_yeri", ""), zaman_coz(belge.get("giris_saati")),
                   zaman_coz(belge.get("cikis_saati")), belge.get("ucret", 0))
