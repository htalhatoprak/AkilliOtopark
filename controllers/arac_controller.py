from datetime import datetime

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QDialog, QHeaderView

from database.depolar import arac_deposu
from models.arac import ARAC_TURLERI, Arac
from models.dogrulama import ad_gecerli, aramada_var, plaka_bicimle
from models.ucret_hesaplayici import UcretHesaplayici
from models.zaman import sure_metni, zaman_metni
from ui.arac_duzenle import Ui_AracDuzenle
from ui.mesajlar import (ad_uyarisi, basari, bilgi, oku, onayla, plaka_onayla,
                         uyari, yaz)
from ui.tablo import satir_ekle, satiri_yaz


class AracController:
    def __init__(self, arac_ui, park_controller, gecmis_controller, islem_controller,
                 rapor_controller, abone_controller):
        self.arac_ui = arac_ui
        self.tablo = arac_ui.tableAraclar
        self.park_controller = park_controller
        self.gecmis_controller = gecmis_controller
        self.islem_controller = islem_controller
        self.rapor_controller = rapor_controller
        self.abone_controller = abone_controller
        self.ucret_hesaplayici = UcretHesaplayici()
        self.araclar = []
        self.otomatik_ad = ""

        arac_ui.comboAracTuru.addItems(ARAC_TURLERI)
        baslik = self.tablo.horizontalHeader()
        baslik.setSectionResizeMode(QHeaderView.Stretch)
        baslik.setSectionResizeMode(4, QHeaderView.ResizeToContents)

        arac_ui.btnGirisYap.clicked.connect(self.aracGirisiYap)
        arac_ui.btnDuzenle.clicked.connect(self.aracDuzenle)
        arac_ui.btnCikisYap.clicked.connect(self.aracCikisiYap)
        arac_ui.txtPlaka.textChanged.connect(self.plakaYazildi)
        arac_ui.txtAracAra.textChanged.connect(lambda _: self.aramaUygula())


    @staticmethod
    def satirBilgileri(arac):
        return [arac.plaka, arac.arac_sahibi, arac.arac_turu, arac.park_yeri,
                zaman_metni(arac.giris_saati), arac.DURUM]

    def durumuOrtala(self, satir):
        self.tablo.item(satir, 5).setTextAlignment(Qt.AlignCenter)

    def yukle(self, araclar):
        for arac in araclar:
            self.listeyeEkle(arac)
        self.bosParkYerleriniGetir()

    def listeyeEkle(self, arac):
        self.araclar.append(arac)
        satir_ekle(self.tablo, self.satirBilgileri(arac))
        self.durumuOrtala(self.tablo.rowCount() - 1)
        self.aramaUygula()

    def listedenCikar(self, satir):
        self.araclar.pop(satir)
        self.tablo.removeRow(satir)
        self.tablo.secimiKaldir()

    def aramaUygula(self):
        aranan = self.arac_ui.txtAracAra.text()
        for satir, arac in enumerate(self.araclar):
            uygun = any(aramada_var(aranan, metin)
                        for metin in (arac.plaka, arac.arac_sahibi, arac.park_yeri))
            self.tablo.setRowHidden(satir, not uygun)
        if self.tablo.currentRow() >= 0 and self.tablo.isRowHidden(self.tablo.currentRow()):
            self.tablo.secimiKaldir()

    def seciliSatir(self, islem):
        satir = self.tablo.currentRow()
        if satir < 0:
            uyari("Araç Seçilmedi", f"Lütfen {islem} istediğiniz aracı tablodan seçin.")
            return None
        return satir

    def bosParkYerleriniGetir(self):
        combo = self.arac_ui.comboParkYeri
        secili = combo.currentText()
        bos_parklar = self.park_controller.bosParkYerleriniGetir()
        rezerve = self.park_controller.rezerveYeri(self.arac_ui.txtPlaka.text())

        combo.clear()
        if rezerve:
            combo.addItems([rezerve] + bos_parklar)
        else:
            combo.addItems(bos_parklar)
            if secili in bos_parklar:
                combo.setCurrentText(secili)

    def plakaYazildi(self, plaka):
        self.bosParkYerleriniGetir()
        ad = next((a.ad_soyad for a in self.abone_controller.aboneler if a.plakasi(plaka)), "")
        if not ad:
            yer = self.park_controller.rezerveYeri(plaka)
            ad = self.park_controller.yerler[yer].rezerve_ad if yer else ""
        if self.arac_ui.txtAracSahibi.text() in ("", self.otomatik_ad):
            self.arac_ui.txtAracSahibi.setText(ad)
            self.otomatik_ad = ad


    def bilgilerGecerli(self, plaka, arac_sahibi, park_yeri, duzenlenen=None):
        if not plaka or not arac_sahibi:
            uyari("Eksik Bilgi", "Lütfen plaka ve araç sahibi bilgilerini girin.")
            return False
        if not ad_gecerli(arac_sahibi):
            ad_uyarisi("Araç sahibi")
            return False
        if any(a is not duzenlenen and a.plakasi(plaka) for a in self.araclar):
            uyari("Tekrarlanan Plaka", "Bu plakalı araç zaten otoparkta bulunuyor.")
            return False
        if not park_yeri:
            uyari("Park Yeri Yok", "Boş park yeri bulunmuyor.")
            return False
        plaka_degisti = duzenlenen is None or not duzenlenen.plakasi(plaka)
        if plaka_degisti and not plaka_onayla(plaka):
            return False
        if duzenlenen is not None and duzenlenen.park_yeri == park_yeri:
            return True

        musait = self.park_controller.yerMusait(park_yeri, plaka)
        if musait is False:
            uyari("Park Yeri Dolu", "Seçilen park yeri artık müsait değil.")
            self.bosParkYerleriniGetir()
        return bool(musait)

    def cikmisAraciKaldir(self, satir):
        arac = self.araclar[satir]
        bilgi("Araç Çıkmış", f"{arac.plaka} için çıkış daha önce yapılmış.")
        self.listedenCikar(satir)
        self.park_controller.yeriYenile(arac.park_yeri)
        self.bosParkYerleriniGetir()


    def aracGirisiYap(self):
        plaka = plaka_bicimle(self.arac_ui.txtPlaka.text())
        arac_sahibi = self.arac_ui.txtAracSahibi.text().strip()
        park_yeri = self.arac_ui.comboParkYeri.currentText()
        if not self.bilgilerGecerli(plaka, arac_sahibi, park_yeri):
            return

        arac = Arac(plaka, arac_sahibi, self.arac_ui.comboAracTuru.currentText(), park_yeri)
        if not yaz(lambda: arac_deposu.ekle(arac)):
            return
        self.park_controller.parkYeriniDoldur(park_yeri)

        mesaj = f"{plaka} plakalı araç {park_yeri} konumuna park edildi."
        ayrilan_yer = self.park_controller.rezervasyonuKaldir(plaka)
        if ayrilan_yer:
            mesaj += f"\n{ayrilan_yer} rezervasyonu kaldırıldı."

        self.islem_controller.aracGirisiEkle(arac)
        self.listeyeEkle(arac)
        self.arac_ui.txtPlaka.clear()
        self.arac_ui.txtAracSahibi.clear()
        self.bosParkYerleriniGetir()
        basari("Araç Girişi Yapıldı", mesaj)


    def aracDuzenle(self):
        satir = self.seciliSatir("düzenlemek")
        if satir is None:
            return
        arac = self.araclar[satir]

        pencere = QDialog(self.tablo.window())
        form = Ui_AracDuzenle()
        form.setupUi(pencere)
        pencere.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        form.labelGirisSaati.setText(f"Giriş saati: {zaman_metni(arac.giris_saati)}")
        form.txtPlaka.setText(arac.plaka)
        form.txtAracSahibi.setText(arac.arac_sahibi)
        form.comboAracTuru.addItems(ARAC_TURLERI)
        form.comboAracTuru.setCurrentText(arac.arac_turu)
        form.comboParkYeri.addItems([arac.park_yeri] + self.park_controller.bosParkYerleriniGetir())
        form.btnVazgec.clicked.connect(pencere.reject)

        def kaydet():
            if self.aracGuncelle(satir, form.txtPlaka.text(), form.txtAracSahibi.text(),
                                 form.comboAracTuru.currentText(), form.comboParkYeri.currentText()):
                pencere.accept()

        form.btnKaydet.clicked.connect(kaydet)
        pencere.exec_()
        pencere.deleteLater()

    def aracGuncelle(self, satir, plaka, arac_sahibi, arac_turu, park_yeri):
        eski = self.araclar[satir]
        plaka, arac_sahibi = plaka_bicimle(plaka), arac_sahibi.strip()
        if not self.bilgilerGecerli(plaka, arac_sahibi, park_yeri, eski):
            return False

        yeni = Arac(plaka, arac_sahibi, arac_turu, park_yeri, eski.giris_saati)
        sonuc = {}
        if not yaz(lambda: sonuc.update(bulundu=arac_deposu.guncelle(eski, yeni))):
            return False
        if not sonuc["bulundu"]:
            self.cikmisAraciKaldir(satir)
            return True

        if eski.park_yeri != park_yeri:
            self.park_controller.parkYeriniDoldur(park_yeri)
            self.park_controller.parkYeriniBosalt(eski.park_yeri)
        self.park_controller.rezervasyonuKaldir(plaka)

        if eski.plaka != plaka:
            self.islem_controller.plakaDuzelt(eski, yeni)

        self.araclar[satir] = yeni
        satiri_yaz(self.tablo, satir, self.satirBilgileri(yeni))
        self.durumuOrtala(satir)
        self.aramaUygula()
        self.bosParkYerleriniGetir()
        return True


    def aracCikisiYap(self):
        satir = self.seciliSatir("çıkış yapmak")
        if satir is None:
            return
        arac = self.araclar[satir]
        tamam, iceride = oku(lambda: arac_deposu.iceride_mi(arac))
        if not tamam:
            return
        if not iceride:
            self.cikmisAraciKaldir(satir)
            return

        kayit, ucret_metni = self.ucretiHesapla(arac)
        if not onayla("Araç Çıkışı", "Araç çıkışını onaylıyor musunuz?",
                      self.cikisBilgileri(kayit, ucret_metni),
                      evet="Çıkışı Onayla", hayir="Vazgeç"):
            return

        if not yaz(lambda: arac_deposu.cikis_yap(arac, kayit)):
            return
        self.park_controller.parkYeriniBosalt(arac.park_yeri)
        self.islem_controller.aracCikisiEkle(kayit)
        self.gecmis_controller.kayitEkle(kayit)
        self.listedenCikar(satir)
        self.bosParkYerleriniGetir()
        self.rapor_controller.raporlariGuncelle()

    def ucretiHesapla(self, arac):
        cikis_saati = max(datetime.now().replace(microsecond=0), arac.giris_saati)
        ucret, ucretli_saniye, abonelik_var = self.ucret_hesaplayici.cikis_ucreti(
            arac, self.abone_controller.aboneler, cikis_saati)
        metin = f"{ucret:.2f} TL"
        if abonelik_var:
            metin += (f" (abonelik dışı süre: {sure_metni(ucretli_saniye)})"
                      if ucretli_saniye else " (aktif abone)")
        return arac.cikis_kaydi(cikis_saati, ucret), metin

    def cikisBilgileri(self, kayit, ucret_metni):
        ayarlar = self.ucret_hesaplayici.ayarlar
        isletme = ayarlar.get("otopark_adi") or "Akıllı Otopark"
        if ayarlar.get("telefon"):
            isletme += f" - {ayarlar['telefon']}"
        return [("Otopark", isletme), ("Plaka", kayit.plaka),
                ("Giriş Saati", zaman_metni(kayit.giris_saati)),
                ("Çıkış Saati", zaman_metni(kayit.cikis_saati)),
                ("Park Süresi", kayit.park_suresi),
                ("Ödenecek Ücret", ucret_metni)]

    def parkBilgileri(self, arac):
        kayit, ucret_metni = self.ucretiHesapla(arac)
        return [("Plaka", arac.plaka), ("Araç Sahibi", arac.arac_sahibi), ("Araç Türü", arac.arac_turu),
                ("Giriş Saati", zaman_metni(arac.giris_saati)),
                ("Geçen Süre", kayit.park_suresi), ("Şu Anki Ücret", ucret_metni)]
