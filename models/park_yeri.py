from models.dogrulama import ayni_plaka


class ParkYeri:
    BOS = "Bos"
    DOLU = "Dolu"
    REZERVE = "Rezerve"
    RENKLER = {BOS: "#22C55E", DOLU: "#EF4444", REZERVE: "#EAB308"}

    def __init__(self, ad, durum=BOS, rezerve_plaka="", rezerve_ad="", manuel=False):
        self.ad = ad
        self.durum = durum if durum in self.RENKLER else self.BOS
        self.rezerve_plaka = rezerve_plaka
        self.rezerve_ad = rezerve_ad
        self.manuel = manuel

    @property
    def renk(self):
        return self.RENKLER[self.durum]

    @property
    def aciklama(self):
        if self.durum == self.REZERVE and self.rezerve_plaka:
            return f"Rezerve: {self.rezerve_plaka} {self.rezerve_ad}".strip()
        return ""

    def rezerve_mi(self, plaka):
        return self.durum == self.REZERVE and ayni_plaka(self.rezerve_plaka, plaka)

    def musait_mi(self, plaka):
        return self.durum == self.BOS or self.rezerve_mi(plaka)

    def belge(self):
        return {"park_yeri": self.ad, "durum": self.durum, "rezerve_plaka": self.rezerve_plaka,
                "rezerve_ad": self.rezerve_ad, "manuel": self.manuel}

    @classmethod
    def belgeden(cls, belge):
        return cls(belge["park_yeri"], belge.get("durum", cls.BOS), belge.get("rezerve_plaka", ""),
                   belge.get("rezerve_ad", ""), belge.get("manuel", False))
