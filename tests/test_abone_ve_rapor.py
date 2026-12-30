import unittest
from datetime import date, datetime, timedelta

from models.abone import Abone, AbonelikOdemesi, ay_ekle
from models.arac import Arac
from models.gecmis_kaydi import GecmisKaydi
from models.park_yeri import ParkYeri
from models.rapor import Rapor


class AboneTesti(unittest.TestCase):

    def abone(self, baslangic, bitis=None):
        return Abone("Deneme Kişi", "05000000000", "16 ABC 123", "Aylık", baslangic, bitis)

    def test_ay_sonu(self):
        self.assertEqual(ay_ekle(date(2026, 1, 31), 1), date(2026, 2, 28))

    def test_ay_sonu_yenilemede_kaymaz(self):
        abone = self.abone(date(2099, 1, 31))
        self.assertEqual(abone.bitis, date(2099, 2, 28))
        self.assertEqual(abone.yenilenmis("Aylık").bitis, date(2099, 3, 31))

    def test_bitmek_uzere(self):
        bugun = date.today()
        self.assertTrue(self.abone(bugun, bugun + timedelta(days=7)).bitmek_uzere)
        self.assertFalse(self.abone(bugun, bugun + timedelta(days=8)).bitmek_uzere)

    def test_suren_abonelik_bitisten_uzar(self):
        bitis = date.today() + timedelta(days=5)
        yeni = self.abone(date.today(), bitis).yenilenmis("Aylık")
        self.assertEqual(yeni.bitis, ay_ekle(bitis, 1))

    def test_suresi_dolan_bugunden_baslar(self):
        eski = self.abone(date(2020, 1, 1))
        yeni = eski.yenilenmis("Yıllık")
        self.assertEqual(yeni.baslangic, date.today())
        self.assertEqual(yeni.onceki_donemler, [(eski.baslangic, eski.bitis)])


class ParkYeriTesti(unittest.TestCase):

    def test_rezerve_yere_yalnizca_sahibi_girer(self):
        yer = ParkYeri("P1", ParkYeri.REZERVE, "16 ABC 123")
        self.assertTrue(yer.musait_mi("16abc123"))
        self.assertFalse(yer.musait_mi("34 XYZ 999"))


class RaporTesti(unittest.TestCase):

    def setUp(self):
        gun = datetime(2026, 3, 10)
        gecmis = [GecmisKaydi("16 ABC 123", "Ali", "Otomobil", "P1", gun.replace(hour=8), gun.replace(hour=10), 135),
                  GecmisKaydi("34 XYZ 999", "Can", "Kamyon", "P2", gun.replace(hour=8), gun.replace(hour=12), 205)]
        icerideki = [Arac("06 AB 123", "Elif", "Otomobil", "P3", gun.replace(hour=18))]
        odemeler = [AbonelikOdemesi("16 ABC 123", "Ali", "Aylık", 2500, date(2026, 3, 10))]
        self.rapor = Rapor(gecmis, icerideki, odemeler, date(2026, 3, 10), date(2026, 3, 10), 1,
                           simdi=datetime(2026, 3, 11))

    def test_gelir(self):
        self.assertEqual(self.rapor.park_geliri, 340)
        self.assertEqual(self.rapor.gunluk_gelirler(), {date(2026, 3, 10): 2840})

    def test_ortalama_sure(self):
        self.assertEqual(self.rapor.ortalama_sure_saat, 3)

    def test_doluluk(self):
        self.assertAlmostEqual(self.rapor.doluluk_orani, 50, places=2)

    def test_saatlik_yogunluk(self):
        yogunluk = self.rapor.saatlik_yogunluk()
        self.assertEqual((yogunluk[8], yogunluk[18], sum(yogunluk)), (2, 1, 3))


if __name__ == "__main__":
    unittest.main()
