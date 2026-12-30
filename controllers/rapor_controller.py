from datetime import date

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import QFileDialog, QVBoxLayout

from database.depolar import arac_deposu, odeme_deposu
from models.rapor import Rapor
from raporlama.disa_aktarim import excel_yaz, pdf_yaz
from raporlama.grafikler import gunluk_gelir_ciz, saatlik_yogunluk_ciz, tur_dagilimi_ciz
from ui.mesajlar import basari, oku, uyari
from ui.tema import grafigi_boya


class RaporController:
    SOL_GRAFIKLER = [gunluk_gelir_ciz, saatlik_yogunluk_ciz]

    def __init__(self, rapor_ui, gecmis_controller, park_controller):
        self.rapor_ui = rapor_ui
        self.gecmis_controller = gecmis_controller
        self.park_controller = park_controller
        self.koyu_tema = False
        self.isletme = {}
        self.rapor = None

        self.grafik, self.canvas = self.grafikAlaniOlustur(rapor_ui.widgetGrafik)
        self.arac_tur_grafik, self.arac_tur_canvas = self.grafikAlaniOlustur(rapor_ui.widgetAracTurGrafik)

        self.bugun = QDate.currentDate()
        rapor_ui.dateBaslangic.setDate(self.bugun.addDays(-29))
        rapor_ui.dateBitis.setDate(self.bugun)
        rapor_ui.btnRaporGetir.clicked.connect(self.raporGetir)
        rapor_ui.btnDisaAktar.clicked.connect(self.disaAktar)
        rapor_ui.comboGrafik.currentIndexChanged.connect(lambda _: self.grafikleriCiz())

    @staticmethod
    def grafikAlaniOlustur(alan):
        figur = Figure(layout="constrained")
        canvas = FigureCanvas(figur)
        duzen = QVBoxLayout(alan)
        duzen.setContentsMargins(5, 5, 5, 5)
        duzen.addWidget(canvas)
        return figur, canvas

    def temaAyarla(self, koyu):
        self.koyu_tema = koyu
        self.grafikleriCiz()


    def raporGetir(self):
        if self.rapor_ui.dateBaslangic.date() > self.rapor_ui.dateBitis.date():
            uyari("Tarih Hatası", "Başlangıç tarihi, bitiş tarihinden sonra olamaz.")
            return False
        return self.raporlariGuncelle()

    def raporlariGuncelle(self):
        self.tarihleriIlerlet()
        baslangic = self.rapor_ui.dateBaslangic.date().toPyDate()
        bitis = self.rapor_ui.dateBitis.date().toPyDate()
        tamam, sonuc = oku(lambda: (arac_deposu.listele()[0], odeme_deposu.aralik(baslangic, bitis)))
        if not tamam:
            return False
        araclar, odemeler = sonuc
        self.rapor = Rapor(self.gecmis_controller.kayitlar, araclar, odemeler, baslangic, bitis,
                           len(self.park_controller.yerler))
        self.ozetiYaz()
        self.grafikleriCiz()
        return True

    def tarihleriIlerlet(self):
        if self.rapor_ui.dateBitis.date() != self.bugun:
            return
        yeni = QDate.currentDate()
        if self.rapor_ui.dateBaslangic.date() == self.bugun.addDays(-29):
            self.rapor_ui.dateBaslangic.setDate(yeni.addDays(-29))
        self.rapor_ui.dateBitis.setDate(yeni)
        self.bugun = yeni

    def ozetiYaz(self):
        self.rapor_ui.labelToplamAracDeger.setText(f"{self.rapor.arac_sayisi} araç")
        self.rapor_ui.labelToplamGelirDeger.setText(
            f"{self.rapor.toplam_gelir:.2f} TL<br>"
            f"<span style='font-size:9pt'>Park: {self.rapor.park_geliri:.2f} TL | "
            f"Abonelik: {self.rapor.abonelik_geliri:.2f} TL</span>")
        self.rapor_ui.labelOrtalamaSureDeger.setText(f"{self.rapor.ortalama_sure_saat:.2f} saat")
        self.rapor_ui.labelDolulukOraniDeger.setText(f"%{self.rapor.doluluk_orani:.1f}")

    def grafikleriCiz(self):
        if self.rapor is None:
            return
        sol_grafik = self.SOL_GRAFIKLER[max(self.rapor_ui.comboGrafik.currentIndex(), 0)]
        for figur, canvas, ciz in ((self.grafik, self.canvas, sol_grafik),
                                   (self.arac_tur_grafik, self.arac_tur_canvas, tur_dagilimi_ciz)):
            figur.clear()
            ciz(figur, self.rapor)
            grafigi_boya(figur, self.koyu_tema)
            canvas.draw()


    def disaAktar(self):
        if not self.raporGetir():
            return
        yol, filtre = QFileDialog.getSaveFileName(
            self.rapor_ui.btnDisaAktar.window(), "Raporu Kaydet", f"otopark_raporu_{date.today()}",
            "Excel Dosyası (*.xlsx);;PDF Dosyası (*.pdf)")
        if not yol:
            return
        if not yol.lower().endswith((".xlsx", ".pdf")):
            yol += ".pdf" if "pdf" in filtre else ".xlsx"
        try:
            if yol.lower().endswith(".pdf"):
                pdf_yaz(self.rapor, yol, self.isletme)
            else:
                excel_yaz(self.rapor, yol, self.isletme)
        except OSError as hata:
            uyari("Dosya Hatası", "Dosya kaydedilemedi. Aynı dosya başka bir programda açıksa "
                                  f"kapatıp tekrar deneyin.\n{hata}")
            return
        basari("Rapor Kaydedildi", f"Rapor kaydedildi:\n{yol}")
