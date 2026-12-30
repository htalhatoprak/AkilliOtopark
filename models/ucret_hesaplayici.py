from datetime import datetime, time, timedelta
from math import ceil

GUN = 24 * 3600


def abonelik_disi_saniye(aboneler, plaka, giris, cikis):
    donemler = []
    for abone in aboneler:
        if abone.plakasi(plaka):
            donemler += abone.donemler

    disarida = 0
    konum = giris
    for baslangic, bitis in sorted(donemler):
        ilk = datetime.combine(baslangic, time.min)
        son = datetime.combine(bitis + timedelta(days=1), time.min)
        if ilk > konum:
            disarida += max((min(ilk, cikis) - konum).total_seconds(), 0)
        konum = max(konum, min(son, cikis))
        if konum >= cikis:
            break
    return disarida + max((cikis - konum).total_seconds(), 0)


class UcretHesaplayici:

    ILK_SAAT_UCRETI = 100
    SONRAKI_SAAT_UCRETI = 35
    GUNLUK_MAKSIMUM = 300

    def __init__(self, ayarlar=None):
        self.ayarlar = ayarlar or {}

    def donem_ucreti(self, saniye):
        ilk_ucret = float(self.ayarlar.get("ilk_saat", self.ILK_SAAT_UCRETI))
        ek_ucret = float(self.ayarlar.get("sonraki_saat", self.SONRAKI_SAAT_UCRETI))
        gunluk = float(self.ayarlar.get("gunluk_maksimum", self.GUNLUK_MAKSIMUM))
        ek_saat = max(ceil(saniye / 3600) - 1, 0)
        return min(ilk_ucret + ek_saat * ek_ucret, max(gunluk, ilk_ucret))

    def sure_ucreti(self, saniye, arac_turu="Otomobil"):
        tam_gun, kalan = divmod(max(saniye, 0), GUN)
        ucret = tam_gun * self.donem_ucreti(GUN)
        if kalan > 0 or tam_gun == 0:
            ucret += self.donem_ucreti(kalan)
        katsayi = float(self.ayarlar.get("katsayilar", {}).get(arac_turu, 1.0))
        return round(ucret * katsayi, 2)

    def cikis_ucreti(self, arac, aboneler, cikis_saati):
        toplam = (cikis_saati - arac.giris_saati).total_seconds()
        if toplam <= 0 and any(abone.plakasi(arac.plaka) and abone.donemde_mi(cikis_saati.date())
                               for abone in aboneler):
            return 0.0, 0, True
        ucretli = abonelik_disi_saniye(aboneler, arac.plaka, arac.giris_saati, cikis_saati)
        abonelik_var = ucretli < toplam
        if abonelik_var and ucretli == 0:
            return 0.0, 0, True
        return self.sure_ucreti(ucretli, arac.arac_turu), ucretli, abonelik_var
