import unittest
from datetime import date, datetime

from models.abone import Abone
from models.arac import Arac
from models.ucret_hesaplayici import UcretHesaplayici

SAAT = 3600


class UcretTesti(unittest.TestCase):

    def setUp(self):
        self.hesaplayici = UcretHesaplayici({"ilk_saat": 100, "sonraki_saat": 35, "gunluk_maksimum": 300,
                                             "katsayilar": {"Kamyon": 1.5}})

    def test_ilk_saat(self):
        self.assertEqual(self.hesaplayici.sure_ucreti(SAAT), 100)

    def test_baslayan_saat_tam_sayilir(self):
        self.assertEqual(self.hesaplayici.sure_ucreti(SAAT + 1), 135)

    def test_gunluk_ust_sinir(self):
        self.assertEqual(self.hesaplayici.sure_ucreti(20 * SAAT), 300)

    def test_her_gun_ayri_ucretlenir(self):
        self.assertEqual(self.hesaplayici.sure_ucreti(25 * SAAT), 300 + 100)

    def test_arac_turu_katsayisi(self):
        self.assertEqual(self.hesaplayici.sure_ucreti(SAAT, "Kamyon"), 150)


class AbonelikliCikisTesti(unittest.TestCase):

    def setUp(self):
        self.hesaplayici = UcretHesaplayici()
        self.abone = Abone("Deneme Kişi", "05000000000", "16 ABC 123", "Aylık", date(2026, 3, 10))

    def cikis(self, giris, cikis, plaka="16 ABC 123"):
        arac = Arac(plaka, "Deneme Kişi", "Otomobil", "P1", giris)
        return self.hesaplayici.cikis_ucreti(arac, [self.abone], cikis)

    def test_abone_ucretsiz(self):
        ucret, ucretli_saniye, abonelik_var = self.cikis(datetime(2026, 3, 15, 8), datetime(2026, 3, 15, 20))
        self.assertEqual((ucret, ucretli_saniye, abonelik_var), (0, 0, True))

    def test_abonelikten_onceki_sure_ucretli(self):
        ucret, ucretli_saniye, _ = self.cikis(datetime(2026, 3, 9, 22), datetime(2026, 3, 10, 12))
        self.assertEqual(ucretli_saniye, 2 * SAAT)
        self.assertEqual(ucret, 135)

    def test_bitis_gunu_abonelige_dahil(self):
        self.assertEqual(self.cikis(datetime(2026, 4, 10, 8), datetime(2026, 4, 10, 23))[0], 0)

    def test_sifir_sureli_park_aboneye_ucretsiz(self):
        an = datetime(2026, 3, 15, 8)
        self.assertEqual(self.cikis(an, an), (0, 0, True))
        self.assertEqual(self.cikis(an, an, "34 XYZ 999")[0], 100)

    def test_baska_plaka_ucretli(self):
        self.assertEqual(self.cikis(datetime(2026, 3, 15, 8), datetime(2026, 3, 15, 9), "34 XYZ 999")[0], 100)


if __name__ == "__main__":
    unittest.main()
