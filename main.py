import sys
import traceback
from datetime import date

from PyQt5.QtCore import QDate, QTimer
from PyQt5.QtWidgets import QApplication, QButtonGroup, QMainWindow, QWidget
from pymongo.errors import PyMongoError

from controllers.abone_controller import AboneController
from controllers.arac_controller import AracController
from controllers.ayarlar_controller import AyarlarController
from controllers.gecmis_kontroller import GecmisController
from controllers.islem_controller import IslemController
from controllers.park_controller import ParkController
from controllers.rapor_controller import RaporController
from database import ornek_veri
from database.depolar import abone_deposu, arac_deposu, gecmis_deposu, park_yeri_deposu
from database.mongo_baglanti import mongodb
from database.onarim import tutarliligi_sagla
from database.plaka_duzelt import eski_plakalari_duzelt
from ui.aboneler import Ui_Aboneler
from ui.ana_ekran import Ui_MainWindow
from ui.araclar import Ui_Araclar
from ui.ayarlar import Ui_Ayarlar
from ui.gecmis import Ui_Gecmis
from ui.mesajlar import hata_goster, onayla, uyari
from ui.park_alani import Ui_ParkAlani
from ui.raporlar import Ui_Raporlar
from ui.tema import temayi_uygula, uygulama_temasi

AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
         "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.acilis_mesajlari = []
        self._tema_yenilendi = False
        self.veritabaniniHazirla()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.bugun = date.today()
        self.tarihiYaz()

        self.ekranlariOlustur()
        self.verileriYukle()
        self.ayarVerileriniUygula(self.ayarlar_controller.veri)
        self.menuyuBagla()

        self.gun_sayaci = QTimer(self)
        self.gun_sayaci.timeout.connect(self.gunuKontrolEt)
        self.gun_sayaci.start(60 * 1000)

        if self.acilis_mesajlari:
            uyari("Kayıt Kontrolü", "\n".join(self.acilis_mesajlari))


    def veritabaniniHazirla(self):
        if not mongodb.baglantiyi_kontrol_et():
            hata_goster("MongoDB Bağlantı Hatası",
                        "MongoDB sunucusu çalışmıyor. MongoDB hizmetini başlatıp tekrar deneyin.")
            sys.exit(1)
        eski_plakalari_duzelt()
        self.acilis_mesajlari += tutarliligi_sagla()
        mongodb.indeksleri_olustur()

        if ornek_veri.sorulsun_mu():
            ornek_veri.soruldu_isaretle()
            if onayla("Örnek Veri", "Veritabanı boş. Programı denemek için uydurma örnek kayıtlar yüklensin mi?"):
                ornek_veri.yukle()

    def sayfaEkle(self, tasarim):
        sayfa = QWidget()
        tasarim.setupUi(sayfa)
        self.ui.stackedWidgetSayfalar.addWidget(sayfa)
        return tasarim, sayfa

    def ekranlariOlustur(self):
        self.park_alani, self.park_widget = self.sayfaEkle(Ui_ParkAlani())
        self.gecmis, self.gecmis_widget = self.sayfaEkle(Ui_Gecmis())
        self.raporlar, self.raporlar_widget = self.sayfaEkle(Ui_Raporlar())
        self.aboneler, self.aboneler_widget = self.sayfaEkle(Ui_Aboneler())
        self.araclar, self.arac_widget = self.sayfaEkle(Ui_Araclar())
        self.ayarlar, self.ayarlar_widget = self.sayfaEkle(Ui_Ayarlar())

        self.islem_controller = IslemController(self.ui)
        self.park_controller = ParkController(self.park_alani, self.ui)
        self.gecmis_controller = GecmisController(self.gecmis)
        self.rapor_controller = RaporController(self.raporlar, self.gecmis_controller, self.park_controller)
        self.abone_controller = AboneController(self.aboneler, self.abonelerDegisti)
        self.arac_controller = AracController(
            self.araclar, self.park_controller, self.gecmis_controller,
            self.islem_controller, self.rapor_controller, self.abone_controller)
        self.park_controller.arac_bilgileri = self.arac_controller.parkBilgileri
        self.ayarlar_controller = AyarlarController(self.ayarlar, self.ayarVerileriniUygula)

    def menuyuBagla(self):
        sayfalar = [(self.ui.btnAnaSayfa, self.ui.sayfaAnaSayfa), (self.ui.btnParkAlani, self.park_widget),
                    (self.ui.btnAboneler, self.aboneler_widget), (self.ui.btnAraclar, self.arac_widget),
                    (self.ui.btnRaporlar, self.raporlar_widget), (self.ui.btnGecmis, self.gecmis_widget),
                    (self.ui.btnAyarlar, self.ayarlar_widget)]
        self.menuGrup = QButtonGroup(self)
        self.menuGrup.setExclusive(True)
        for buton, sayfa in sayfalar:
            self.menuGrup.addButton(buton)
            buton.clicked.connect(lambda _, s=sayfa: self.ui.stackedWidgetSayfalar.setCurrentWidget(s))

        self.ui.btnAraclar.clicked.connect(lambda _: self.arac_controller.bosParkYerleriniGetir())
        self.ui.btnRaporlar.clicked.connect(lambda _: self.rapor_controller.raporlariGuncelle())
        self.ui.btnAbonelikUyari.clicked.connect(lambda _: self.ui.btnAboneler.click())
        self.ui.btnCikis.clicked.connect(self.close)

        acilis = {"Park Alanı": self.ui.btnParkAlani, "Araçlar": self.ui.btnAraclar,
                  "Aboneler": self.ui.btnAboneler, "Raporlar": self.ui.btnRaporlar,
                  "Geçmiş": self.ui.btnGecmis}
        acilis.get(self.ayarlar_controller.veri["varsayilan_ekran"], self.ui.btnAnaSayfa).click()

    def verileriYukle(self):
        araclar, hatali_arac = arac_deposu.listele()
        gecmis, hatali_gecmis = gecmis_deposu.listele()
        aboneler, hatali_abone = abone_deposu.listele()

        self.park_controller.yukle(park_yeri_deposu.listele()[0], araclar)
        self.arac_controller.yukle(araclar)
        self.gecmis_controller.yukle(gecmis)
        self.abone_controller.yukle(aboneler)
        self.islem_controller.yukle()
        self.abonelerDegisti()

        for ad, plakalar in (("Araç", hatali_arac), ("Geçmiş", hatali_gecmis), ("Abone", hatali_abone)):
            if plakalar:
                devami = " ..." if len(plakalar) > 10 else ""
                self.acilis_mesajlari.append(
                    f"{ad} kaydı okunamadı ({len(plakalar)} adet): {', '.join(plakalar[:10])}{devami}")


    def tarihiYaz(self):
        self.ui.labelTarih.setText(f"{self.bugun.day} {AYLAR[self.bugun.month - 1]} {self.bugun.year}")

    def abonelerDegisti(self):
        self.rapor_controller.raporlariGuncelle()
        self.abonelikUyarisiniGoster()

    def abonelikUyarisiniGoster(self):
        bitecekler = self.abone_controller.bitmekUzereOlanlar()
        self.ui.btnAbonelikUyari.setVisible(bool(bitecekler))
        kisiler = [f"{a.plaka} ({f'{a.kalan_gun} gün' if a.kalan_gun else 'bugün'})" for a in bitecekler[:3]]
        if len(bitecekler) > 3:
            kisiler.append(f"ve {len(bitecekler) - 3} abone daha")
        self.ui.btnAbonelikUyari.setText(f"Aboneliği bitmek üzere: {', '.join(kisiler)}")
        self.ui.btnAbonelikUyari.setToolTip("Abone Yönetimi ekranını açar")

    def gunuKontrolEt(self):
        if date.today() == self.bugun:
            return
        dun, self.bugun = self.bugun, date.today()
        self.tarihiYaz()
        self.abone_controller.gunDegisti()
        self.gecmis_controller.gunDegisti(QDate(dun))
        self.abonelerDegisti()

    def ayarVerileriniUygula(self, veri):
        self.arac_controller.ucret_hesaplayici.ayarlar = veri
        koyu = veri["tema"] == "Koyu Tema"
        temayi_uygula(self, koyu)

        ad = veri["otopark_adi"]
        self.setWindowTitle(ad)
        self.ui.labelLogo.setWordWrap(True)
        self.ui.labelLogo.setText(ad.replace("i", "İ").replace("ı", "I").upper())
        self.ui.labelBaslik.setText(f"{ad} Yönetim Paneli")
        self.rapor_controller.isletme = veri
        self.rapor_controller.temaAyarla(koyu)


    def showEvent(self, event):
        super().showEvent(event)
        if not self._tema_yenilendi:
            self._tema_yenilendi = True
            QTimer.singleShot(0, self.temayiYenile)

    def temayiYenile(self):
        veri = self.ayarlar_controller.veri
        if veri["tema"] == "Koyu Tema":
            temayi_uygula(self, False)
            self.ayarVerileriniUygula(veri)

    def closeEvent(self, event):
        mongodb.baglantiyi_kapat()
        event.accept()


def beklenmeyenHata(tur, hata, iz):
    traceback.print_exception(tur, hata, iz)
    if issubclass(tur, PyMongoError):
        uyari("Bağlantı Hatası", f"Veritabanına ulaşılamadı. MongoDB hizmetini kontrol edin.\n{hata}")
    elif issubclass(tur, Exception):
        hata_goster("Beklenmeyen Hata", f"İşlem tamamlanamadı:\n{tur.__name__}: {hata}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    uygulama_temasi(False)
    try:
        pencere = AnaPencere()
    except Exception as hata:
        beklenmeyenHata(type(hata), hata, hata.__traceback__)
        sys.exit(1)
    sys.excepthook = beklenmeyenHata
    pencere.showMaximized()
    sys.exit(app.exec_())
