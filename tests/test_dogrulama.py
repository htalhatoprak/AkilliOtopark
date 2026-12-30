import unittest

from models.dogrulama import (ad_gecerli, aramada_var, ayni_plaka, cep_telefonu_gecerli,
                              plaka_bicimle, plaka_gecerli, yabanci_plaka_olabilir)


class PlakaTesti(unittest.TestCase):

    def test_gecerli_plakalar(self):
        for plaka in ("16 ABC 123", "34AB1234", "06 a 12345"):
            self.assertTrue(plaka_gecerli(plaka), plaka)

    def test_gecersiz_plakalar(self):
        for plaka in ("82 ABC 123", "00 AB 123", "16 QX 123", "ABC", ""):
            self.assertFalse(plaka_gecerli(plaka), plaka)

    def test_bicimlendirme(self):
        self.assertEqual(plaka_bicimle("16abc123"), "16 ABC 123")

    def test_bosluk_ve_harf_boyutu_fark_etmez(self):
        self.assertTrue(ayni_plaka("16 ABC 123", "16abc123"))

    def test_turkce_klavyede_buyuk_i(self):
        self.assertEqual(plaka_bicimle("34 İST 123"), "34 IST 123")
        self.assertTrue(plaka_gecerli("34 İST 123"))
        self.assertTrue(ayni_plaka("34 İST 123", "34ist123"))

    def test_yabanci_plaka(self):
        self.assertTrue(yabanci_plaka_olabilir("B-MW 1234"))
        for plaka in ("???", "ABCD", "1"):
            self.assertFalse(yabanci_plaka_olabilir(plaka), plaka)


class KisiBilgisiTesti(unittest.TestCase):

    def test_ad(self):
        for ad in ("Çağla Şahin", "Ali", "A. Nur Işık"):
            self.assertTrue(ad_gecerli(ad), ad)
        for ad in ("12345", "A", "Ali1", "", "--"):
            self.assertFalse(ad_gecerli(ad), ad)

    def test_cep_telefonu(self):
        self.assertTrue(cep_telefonu_gecerli("05551234567"))
        for telefon in ("01111111111", "0555123456", "0555123456a"):
            self.assertFalse(cep_telefonu_gecerli(telefon), telefon)

    def test_turkce_arama(self):
        self.assertTrue(aramada_var("ilhan", "İlhan Işık"))
        self.assertTrue(aramada_var("ışık", "İlhan Işık"))
        self.assertTrue(aramada_var("ornek", "Şule Örnek"))
        self.assertTrue(aramada_var("16abc", "16 ABC 123"))
        self.assertFalse(aramada_var("can", "İlhan Işık"))


if __name__ == "__main__":
    unittest.main()
