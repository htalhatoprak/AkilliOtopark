from PyQt5.QtCore import QDate, Qt
from PyQt5.QtWidgets import QAbstractItemView, QHeaderView, QTableWidgetItem

from models.dogrulama import aramada_var, turkce_sira
from models.zaman import zaman_metni
from ui.mesajlar import bilgi, uyari


class SiralanabilirTabloItem(QTableWidgetItem):
    def __init__(self, metin, siralama_degeri):
        super().__init__(str(metin))
        self.setTextAlignment(Qt.AlignCenter)
        self.siralama_degeri = siralama_degeri

    def __lt__(self, other):
        return self.siralama_degeri < other.siralama_degeri


class GecmisController:
    ILK_TARIH = QDate(2020, 1, 1)
    SIRALAMALAR = [(4, Qt.DescendingOrder), (4, Qt.DescendingOrder), (4, Qt.AscendingOrder),
                   (0, Qt.AscendingOrder), (0, Qt.DescendingOrder),
                   (1, Qt.AscendingOrder), (1, Qt.DescendingOrder),
                   (7, Qt.AscendingOrder), (7, Qt.DescendingOrder)]

    def __init__(self, gecmis_ui):
        self.gecmis_ui = gecmis_ui
        self.tablo = gecmis_ui.tableGecmis
        self.kayitlar = []
        self.aktif_filtre = None

        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        for sutun in (4, 5):
            self.tablo.horizontalHeader().setSectionResizeMode(sutun, QHeaderView.Fixed)
            self.tablo.setColumnWidth(sutun, 180)
        self.tablo.horizontalHeader().setFixedHeight(40)
        self.tablo.verticalHeader().setDefaultSectionSize(36)
        self.tablo.verticalHeader().setVisible(False)
        self.tablo.setEditTriggers(QAbstractItemView.NoEditTriggers)
        gecmis_ui.dateBaslangic.setDate(self.ILK_TARIH)
        gecmis_ui.dateBitis.setDate(QDate.currentDate())

        gecmis_ui.btnFiltrele.clicked.connect(self.filtrele)
        gecmis_ui.btnFiltreTemizle.clicked.connect(self.filtreleriTemizle)
        gecmis_ui.comboSirala.currentIndexChanged.connect(self.sirala)
        self.tablo.cellDoubleClicked.connect(self.detayGoster)

    def yukle(self, kayitlar):
        for kayit in kayitlar:
            self.satirEkle(kayit)
        self.gorunumuYenile()

    def kayitEkle(self, kayit):
        self.satirEkle(kayit)
        self.gorunumuYenile()

    def satirEkle(self, kayit):
        self.kayitlar.append(kayit)
        satir = self.tablo.rowCount()
        self.tablo.insertRow(satir)
        hucreler = [(kayit.plaka, kayit.plaka),
                    (kayit.arac_sahibi, turkce_sira(kayit.arac_sahibi)),
                    (kayit.arac_turu, kayit.arac_turu), (kayit.park_yeri, kayit.park_yeri),
                    (zaman_metni(kayit.giris_saati), kayit.giris_saati),
                    (zaman_metni(kayit.cikis_saati), kayit.cikis_saati),
                    (kayit.park_suresi, kayit.sure_saniye), (f"{kayit.ucret:.2f}", kayit.ucret)]
        for sutun, (metin, siralama_degeri) in enumerate(hucreler):
            self.tablo.setItem(satir, sutun, SiralanabilirTabloItem(metin, siralama_degeri))
        self.tablo.item(satir, 0).kayit = kayit

    def satirdakiKayit(self, satir):
        return self.tablo.item(satir, 0).kayit

    def gorunumuYenile(self):
        self.sirala()
        self.filtreyiUygula()

    def sirala(self):
        sutun, yon = self.SIRALAMALAR[max(self.gecmis_ui.comboSirala.currentIndex(), 0)]
        self.tablo.sortItems(sutun, yon)

    def filtrele(self):
        baslangic = self.gecmis_ui.dateBaslangic.date().toPyDate()
        bitis = self.gecmis_ui.dateBitis.date().toPyDate()
        if baslangic > bitis:
            uyari("Tarih Hatası", "Başlangıç tarihi, bitiş tarihinden sonra olamaz.")
            return
        self.aktif_filtre = (self.gecmis_ui.txtPlakaAra.text(), self.gecmis_ui.txtAracSahibiAra.text(),
                             baslangic, bitis)
        self.filtreyiUygula()

    def filtreyiUygula(self):
        for satir in range(self.tablo.rowCount()):
            self.tablo.setRowHidden(satir, not self.filtreyeUygun(self.satirdakiKayit(satir)))

    def filtreyeUygun(self, kayit):
        if self.aktif_filtre is None:
            return True
        plaka, sahip, baslangic, bitis = self.aktif_filtre
        return (aramada_var(plaka, kayit.plaka) and aramada_var(sahip, kayit.arac_sahibi)
                and baslangic <= kayit.cikis_saati.date() <= bitis)

    def filtreleriTemizle(self):
        self.gecmis_ui.txtPlakaAra.clear()
        self.gecmis_ui.txtAracSahibiAra.clear()
        self.gecmis_ui.dateBaslangic.setDate(self.ILK_TARIH)
        self.gecmis_ui.dateBitis.setDate(QDate.currentDate())
        self.aktif_filtre = None
        self.filtreyiUygula()

    def gunDegisti(self, dun):
        if self.gecmis_ui.dateBitis.date() == dun:
            self.gecmis_ui.dateBitis.setDate(QDate.currentDate())

    def detayGoster(self, satir, sutun):
        kayit = self.satirdakiKayit(satir)
        bilgi("Araç Geçmişi Detayları", satirlar=[
            ("Plaka", kayit.plaka), ("Araç Sahibi", kayit.arac_sahibi),
            ("Araç Türü", kayit.arac_turu), ("Park Yeri", kayit.park_yeri),
            ("Giriş Saati", zaman_metni(kayit.giris_saati)),
            ("Çıkış Saati", zaman_metni(kayit.cikis_saati)),
            ("Park Süresi", kayit.park_suresi), ("Ücret", f"{kayit.ucret:.2f} TL")])
