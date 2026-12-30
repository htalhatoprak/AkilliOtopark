from PyQt5.QtWidgets import QHeaderView

from database.depolar import islem_deposu
from models.zaman import zaman_metni
from ui.mesajlar import oku, yaz
from ui.tablo import satiri_yaz


class IslemController:
    SATIR_SAYISI = 10

    def __init__(self, ana_ekran):
        self.tablo = ana_ekran.tableSonIslemler
        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tablo.verticalHeader().setDefaultSectionSize(65)
        self.tablo.setMinimumHeight(200)
        self.tablo.verticalHeader().setVisible(False)

    def yukle(self):
        tamam, islemler = oku(lambda: islem_deposu.son_islemler(self.SATIR_SAYISI))
        for bilgiler in islemler if tamam else []:
            self.satirEkle(bilgiler)

    def satirEkle(self, bilgiler):
        self.tablo.insertRow(0)
        satiri_yaz(self.tablo, 0, bilgiler[:4] + [self.ucretMetni(bilgiler[4])])
        if self.tablo.rowCount() > self.SATIR_SAYISI:
            self.tablo.removeRow(self.SATIR_SAYISI)

    @staticmethod
    def ucretMetni(ucret):
        try:
            return f"{float(ucret):.2f}"
        except ValueError:
            return ucret

    def islemKaydet(self, bilgiler):
        if yaz(lambda: islem_deposu.ekle(bilgiler)):
            self.satirEkle(bilgiler)

    def aracGirisiEkle(self, arac):
        self.islemKaydet([arac.plaka, "Giriş", zaman_metni(arac.giris_saati), "-", "-"])

    def aracCikisiEkle(self, kayit):
        self.islemKaydet([kayit.plaka, "Çıkış", zaman_metni(kayit.giris_saati),
                          zaman_metni(kayit.cikis_saati), str(kayit.ucret)])

    def plakaDuzelt(self, eski, yeni):
        giris = zaman_metni(eski.giris_saati)
        if yaz(lambda: islem_deposu.plaka_degistir(eski.plaka, yeni.plaka, giris)):
            for satir in range(self.tablo.rowCount()):
                if (self.tablo.item(satir, 0).text(), self.tablo.item(satir, 2).text()) == (eski.plaka, giris):
                    self.tablo.item(satir, 0).setText(yeni.plaka)
