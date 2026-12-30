from datetime import date, timedelta

from PyQt5.QtCore import QDate, Qt
from PyQt5.QtWidgets import QDialog, QHeaderView

from database.depolar import abone_deposu, arac_deposu, ayar_deposu, odeme_deposu
from models.abone import ABONELIK_AYLARI, Abone, AbonelikOdemesi
from models.ayarlar import abonelik_tarifesi
from models.dogrulama import ad_gecerli, aramada_var, cep_telefonu_gecerli, plaka_bicimle
from ui.mesajlar import ad_uyarisi, oku, onayla, plaka_onayla, uyari, yaz
from ui.odeme_gecmisi import Ui_OdemeGecmisi
from ui.tablo import satir_ekle, satiri_yaz


class AboneController:
    EN_GEC_BASLANGIC = 90

    def __init__(self, abone_ui, degisince):
        self.abone_ui = abone_ui
        self.tablo = abone_ui.tableAboneler
        self.degisince = degisince
        self.aboneler = []

        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.formuTemizle()

        abone_ui.btnAboneEkle.clicked.connect(self.aboneEkle)
        abone_ui.btnAboneGuncelle.clicked.connect(self.aboneGuncelle)
        abone_ui.btnAboneYenile.clicked.connect(self.aboneYenile)
        abone_ui.btnOdemeGecmisi.clicked.connect(self.odemeGecmisi)
        abone_ui.btnAboneSil.clicked.connect(self.aboneSil)
        abone_ui.btnAboneTemizle.clicked.connect(self.formuTemizle)
        abone_ui.comboAbonelikTuru.currentIndexChanged.connect(self.bitisTarihiniHesapla)
        abone_ui.dateBaslangic.dateChanged.connect(self.bitisTarihiniHesapla)
        abone_ui.lineAboneAra.textChanged.connect(self.aboneAra)
        self.tablo.itemSelectionChanged.connect(self.aboneSecildi)


    @staticmethod
    def satirBilgileri(abone):
        return [abone.ad_soyad, abone.telefon, abone.plaka, abone.abonelik_turu,
                f"{abone.baslangic:%d.%m.%Y}", f"{abone.bitis:%d.%m.%Y}", abone.durum]

    def yukle(self, aboneler):
        for abone in aboneler:
            self.listeyeEkle(abone)

    def listeyeEkle(self, abone):
        self.aboneler.append(abone)
        satir_ekle(self.tablo, self.satirBilgileri(abone))

    def satiriGuncelle(self, satir, abone):
        self.aboneler[satir] = abone
        satiri_yaz(self.tablo, satir, self.satirBilgileri(abone))

    def seciliSatir(self, islem):
        satir = self.tablo.currentRow()
        if satir < 0:
            uyari("Seçim Yok", f"Lütfen {islem} aboneliği seçin.")
            return None
        return satir

    def aboneAra(self, aranan):
        for satir, abone in enumerate(self.aboneler):
            uygun = aramada_var(aranan, abone.ad_soyad) or aramada_var(aranan, abone.plaka)
            self.tablo.setRowHidden(satir, not uygun)
        if self.tablo.currentRow() >= 0 and self.tablo.isRowHidden(self.tablo.currentRow()):
            self.formuTemizle()

    def bitmekUzereOlanlar(self):
        return sorted((a for a in self.aboneler if a.bitmek_uzere), key=lambda a: a.bitis)

    def gunDegisti(self):
        for satir, abone in enumerate(self.aboneler):
            self.satiriGuncelle(satir, abone)
        if self.tablo.currentRow() < 0 and not self.abone_ui.linePlaka.text():
            self.formuTemizle()


    def formuTemizle(self):
        for alan in (self.abone_ui.lineAdSoyad, self.abone_ui.lineTelefon, self.abone_ui.linePlaka):
            alan.clear()
        self.abone_ui.comboAbonelikTuru.setCurrentIndex(0)
        self.abone_ui.dateBaslangic.setDate(QDate.currentDate())
        self.abone_ui.dateBitis.setDate(QDate.currentDate())

        self.tablo.blockSignals(True)
        self.tablo.clearSelection()
        self.tablo.setCurrentCell(-1, -1)
        self.tablo.blockSignals(False)

    def aboneSecildi(self):
        satir = self.tablo.currentRow()
        if satir < 0:
            return
        abone = self.aboneler[satir]
        self.abone_ui.lineAdSoyad.setText(abone.ad_soyad)
        self.abone_ui.lineTelefon.setText(abone.telefon)
        self.abone_ui.linePlaka.setText(abone.plaka)
        self.abone_ui.comboAbonelikTuru.setCurrentText(abone.abonelik_turu)
        self.abone_ui.dateBaslangic.setDate(QDate(abone.baslangic))
        self.abone_ui.dateBitis.setDate(QDate(abone.bitis))

    def bitisTarihiniHesapla(self):
        ay = ABONELIK_AYLARI.get(self.abone_ui.comboAbonelikTuru.currentText())
        baslangic = self.abone_ui.dateBaslangic.date()
        satir = self.tablo.currentRow()
        if ay and satir >= 0 and baslangic == QDate(self.aboneler[satir].baslangic):
            abone = self.aboneler[satir]
            tur = self.abone_ui.comboAbonelikTuru.currentText()
            bitis = abone.bitis if tur == abone.abonelik_turu else abone.yenilenmis(tur).bitis
            self.abone_ui.dateBitis.setDate(QDate(bitis))
            return
        self.abone_ui.dateBitis.setDate(baslangic.addMonths(ay) if ay else QDate.currentDate())

    def formBilgileri(self, haric=None):
        ad_soyad = self.abone_ui.lineAdSoyad.text().strip()
        telefon = self.abone_ui.lineTelefon.text().strip()
        plaka = plaka_bicimle(self.abone_ui.linePlaka.text())
        tur = self.abone_ui.comboAbonelikTuru.currentText()

        if tur not in ABONELIK_AYLARI:
            uyari("Eksik Bilgi", "Lütfen abonelik türü seçin.")
        elif not ad_soyad or not telefon or not plaka:
            uyari("Eksik Bilgi", "Lütfen tüm alanları doldurun.")
        elif not ad_gecerli(ad_soyad):
            ad_uyarisi("Ad soyad")
        elif any(a is not haric and a.plakasi(plaka) for a in self.aboneler):
            uyari("Mükerrer Kayıt", "Bu plakaya ait bir abonelik zaten mevcut.")
        elif not cep_telefonu_gecerli(telefon):
            uyari("Geçersiz Telefon", "Telefon numarası 05XXXXXXXXX formatında olmalıdır.")
        elif (haric and haric.plakasi(plaka)) or plaka_onayla(plaka):
            return ad_soyad, telefon, plaka, tur
        return None


    def tarife(self, abonelik_turu):
        tamam, ayarlar = oku(ayar_deposu.getir)
        return abonelik_tarifesi(ayarlar, abonelik_turu) if tamam else None

    @staticmethod
    def odemeOnayi(baslik, abone, tutar):
        return onayla(baslik, "Ödeme alındı mı?",
                      [("Plaka", abone.plaka), ("Abonelik Türü", abone.abonelik_turu),
                       ("Bitiş", f"{abone.bitis:%d.%m.%Y}"), ("Tutar", f"{tutar:.0f} TL")])

    def odemeyleKaydet(self, abone, tutar, eski=None):
        odeme = AbonelikOdemesi(abone.plaka, abone.ad_soyad, abone.abonelik_turu, tutar)
        sonuc = {}
        if not yaz(lambda: sonuc.update(bulundu=abone_deposu.odemeyle_kaydet(abone, odeme, eski))):
            return False
        if not sonuc["bulundu"]:
            uyari("Abone Bulunamadı", f"{abone.plaka} aboneliği başka bir pencereden silinmiş. Ödeme kaydedilmedi.")
            self.listedenCikar(self.aboneler.index(eski))
            return False
        return True

    def listedenCikar(self, satir):
        self.formuTemizle()
        self.aboneler.pop(satir)
        self.tablo.removeRow(satir)
        self.islemBitti()

    def aracIceride(self, abone, islem):
        tamam, iceride = oku(lambda: arac_deposu.plaka_iceride_mi(abone.plaka))
        if tamam and iceride:
            uyari("Araç İçeride", f"{abone.plaka} plakalı araç otoparkta. {islem} için önce araç çıkışını yapın.")
        return not tamam or iceride

    def aboneEkle(self):
        bilgiler = self.formBilgileri()
        if bilgiler is None:
            return
        baslangic = self.abone_ui.dateBaslangic.date().toPyDate()
        if not date.today() <= baslangic <= date.today() + timedelta(days=self.EN_GEC_BASLANGIC):
            uyari("Geçersiz Tarih", "Başlangıç tarihi bugünden önce veya "
                                    f"{self.EN_GEC_BASLANGIC} günden daha ileri olamaz.")
            return
        abone = Abone(*bilgiler, baslangic)
        tutar = self.tarife(abone.abonelik_turu)
        if tutar is None or not self.odemeOnayi("Yeni Abonelik", abone, tutar):
            return
        if self.odemeyleKaydet(abone, tutar):
            self.listeyeEkle(abone)
            self.islemBitti()

    def aboneGuncelle(self):
        satir = self.seciliSatir("güncellenecek")
        if satir is None:
            return
        eski = self.aboneler[satir]
        bilgiler = self.formBilgileri(eski)
        if bilgiler is None:
            return
        ad_soyad, telefon, plaka, tur = bilgiler
        baslangic = self.abone_ui.dateBaslangic.date().toPyDate()
        if (tur, baslangic) != (eski.abonelik_turu, eski.baslangic):
            uyari("Abonelik Süresi",
                  "Güncelle ile yalnızca ad, telefon ve plaka değiştirilebilir.\n"
                  "Aboneliği uzatmak veya türünü değiştirmek için Yenile'yi kullanın.")
            return

        if not eski.plakasi(plaka) and self.aracIceride(eski, "Plakayı değiştirmek"):
            return
        yeni = Abone(ad_soyad, telefon, plaka, tur, eski.baslangic, eski.bitis, eski.onceki_donemler)
        if yaz(lambda: abone_deposu.bilgileri_guncelle(eski, yeni)):
            self.satiriGuncelle(satir, yeni)
            self.islemBitti()

    def aboneYenile(self):
        satir = self.seciliSatir("yenilenecek")
        if satir is None:
            return
        tur = self.abone_ui.comboAbonelikTuru.currentText()
        if tur not in ABONELIK_AYLARI:
            uyari("Eksik Bilgi", "Lütfen abonelik türü seçin.")
            return
        eski = self.aboneler[satir]
        if (self.abone_ui.lineAdSoyad.text().strip() != eski.ad_soyad
                or self.abone_ui.lineTelefon.text().strip() != eski.telefon
                or not eski.plakasi(self.abone_ui.linePlaka.text())):
            uyari("Kaydedilmemiş Değişiklik",
                  "Ad, telefon veya plaka değiştirilmiş. Yenilemeden önce Güncelle ile kaydedin.")
            return
        yeni = eski.yenilenmis(tur)
        tutar = self.tarife(tur)
        if tutar is None or not self.odemeOnayi("Abonelik Yenile", yeni, tutar):
            return
        if self.odemeyleKaydet(yeni, tutar, eski):
            self.satiriGuncelle(satir, yeni)
            self.islemBitti()

    def aboneSil(self):
        satir = self.seciliSatir("silinecek")
        if satir is None:
            return
        abone = self.aboneler[satir]
        if self.aracIceride(abone, "Aboneliği silmek"):
            return
        if not onayla("Abone Sil", "Bu aboneliği silmek istediğinize emin misiniz?",
                      [("Ad Soyad", abone.ad_soyad), ("Plaka", abone.plaka),
                       ("Bitiş", f"{abone.bitis:%d.%m.%Y}")],
                      evet="Sil", hayir="Vazgeç", tehlikeli=True):
            return
        if yaz(lambda: abone_deposu.sil(abone)):
            self.listedenCikar(satir)

    def odemeGecmisi(self):
        satir = self.seciliSatir("ödemelerini görmek istediğiniz")
        if satir is None:
            return
        abone = self.aboneler[satir]
        tamam, odemeler = oku(lambda: odeme_deposu.aboneninkiler(abone.plaka))
        if not tamam:
            return

        pencere = QDialog(self.tablo.window())
        form = Ui_OdemeGecmisi()
        form.setupUi(pencere)
        pencere.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
        form.labelOdemeBaslik.setText(f"{abone.plaka} - {abone.ad_soyad}")
        form.tableOdemeler.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        for odeme in odemeler:
            satir_ekle(form.tableOdemeler, [f"{odeme.tarih:%d.%m.%Y}", odeme.ad_soyad,
                                            odeme.abonelik_turu, f"{odeme.tutar:.2f} TL"])
        toplam = sum(odeme.tutar for odeme in odemeler)
        form.labelOdemeToplam.setText(f"{len(odemeler)} ödeme, toplam {toplam:.2f} TL")
        form.btnKapat.clicked.connect(pencere.accept)
        pencere.exec_()
        pencere.deleteLater()

    def islemBitti(self):
        self.formuTemizle()
        self.aboneAra(self.abone_ui.lineAboneAra.text())
        self.degisince()
