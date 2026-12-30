from PyQt5.QtWidgets import QButtonGroup, QPushButton, QSizePolicy

from database.depolar import arac_deposu, park_yeri_deposu
from models.dogrulama import ad_gecerli, plaka_bicimle
from models.park_yeri import ParkYeri
from ui.mesajlar import (ad_uyarisi, bilgi, metin_sor, oku, onayla, plaka_onayla,
                         secenek_sor, uyari, yaz)


class ParkController:
    BLOK_KAPASITESI = 30
    SUTUN_SAYISI = 5

    def __init__(self, park_alani, ana_ekran):
        self.park_alani = park_alani
        self.ana_ekran = ana_ekran
        self.yerler = {}
        self.butonlar = {}
        self.aktif_filtre = None
        self.arac_bilgileri = None

        self.filtreButonlariniBagla()
        self.blokOlustur(park_alani.gridParkYerleriA, 1)
        self.blokOlustur(park_alani.gridParkYerleriB, 1 + self.BLOK_KAPASITESI)
        self.ekraniYenile()


    def filtreButonlariniBagla(self):
        self.filtre_grubu = QButtonGroup()
        self.filtre_grubu.setExclusive(True)
        filtreler = [(self.park_alani.btnTumParklar, None), (self.park_alani.btnBosParklar, ParkYeri.BOS),
                     (self.park_alani.btnDoluParklar, ParkYeri.DOLU),
                     (self.park_alani.btnRezerveParklar, ParkYeri.REZERVE)]
        for buton, durum in filtreler:
            buton.setCheckable(True)
            self.filtre_grubu.addButton(buton)
            buton.clicked.connect(lambda _, d=durum: self.parkYerleriniFiltrele(d))
        self.park_alani.btnTumParklar.setChecked(True)

    def blokOlustur(self, izgara, ilk_no):
        for i in range(self.BLOK_KAPASITESI):
            ad = f"P{ilk_no + i}"
            buton = QPushButton(ad)
            buton.setMinimumSize(90, 28)
            buton.setMaximumSize(90, 60)
            buton.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)
            buton.clicked.connect(lambda _, a=ad: self.parkTiklandi(a))
            izgara.addWidget(buton, i // self.SUTUN_SAYISI, i % self.SUTUN_SAYISI)
            self.butonlar[ad] = buton
            self.yeriGoster(ParkYeri(ad))


    def bosParkYerleriniGetir(self):
        return [ad for ad, yer in self.yerler.items() if yer.durum == ParkYeri.BOS]

    def rezerveYeri(self, plaka):
        return next((ad for ad, yer in self.yerler.items() if yer.rezerve_mi(plaka)), None)

    def durumSayilari(self):
        durumlar = [yer.durum for yer in self.yerler.values()]
        return {durum: durumlar.count(durum) for durum in ParkYeri.RENKLER}


    def yeriGoster(self, yer):
        if yer.ad not in self.butonlar:
            return
        self.yerler[yer.ad] = yer
        buton = self.butonlar[yer.ad]
        buton.setProperty("durum", yer.durum)
        buton.setToolTip(yer.aciklama)
        buton.setStyleSheet(
            f"QPushButton {{ background-color: {yer.renk}; color: white; border: none; "
            f"border-radius: 8px; font-size: 12px; font-weight: bold; }} "
            f"QPushButton:hover {{ border: 2px solid #334155; }}")

    def ekraniYenile(self):
        self.parkYerleriniFiltrele(self.aktif_filtre)
        self.parkBilgileriniGuncelle()

    def parkYerleriniFiltrele(self, durum):
        self.aktif_filtre = durum
        for ad, yer in self.yerler.items():
            self.butonlar[ad].setVisible(durum is None or yer.durum == durum)

    def parkBilgileriniGuncelle(self):
        sayilar = self.durumSayilari()
        toplam = len(self.yerler)
        bos, dolu, rezerve = (sayilar[d] for d in (ParkYeri.BOS, ParkYeri.DOLU, ParkYeri.REZERVE))
        self.park_alani.labelParkBilgisi.setText(
            f"Toplam Park Yeri: {toplam} | Boş: {bos} | Dolu: {dolu} | Rezerve: {rezerve}")
        self.ana_ekran.labelToplamDeger.setText(str(toplam))
        self.ana_ekran.labelBosDeger.setText(str(bos))
        self.ana_ekran.labelDoluDeger.setText(str(dolu))
        self.ana_ekran.labelRezerveDeger.setText(str(rezerve))
        self.ana_ekran.labelDolulukDeger.setText(f"%{dolu / toplam * 100:.1f}")


    def yukle(self, yerler, araclar):
        for yer in yerler:
            self.yeriGoster(yer)
        for arac in araclar:
            self.yeriGoster(ParkYeri(arac.park_yeri, ParkYeri.DOLU))
        self.ekraniYenile()

    def yeriKaydet(self, yer):
        if not yaz(lambda: park_yeri_deposu.kaydet(yer)):
            return False
        self.yeriGoster(yer)
        self.ekraniYenile()
        return True

    def yeriYenile(self, ad):
        tamam, sonuc = oku(lambda: (arac_deposu.yerde_arac_var_mi(ad), park_yeri_deposu.getir(ad)))
        if not tamam:
            return False, False
        arac_var, yer = sonuc
        self.yeriGoster(ParkYeri(ad, ParkYeri.DOLU) if arac_var else yer)
        self.ekraniYenile()
        return True, arac_var

    def yerMusait(self, ad, plaka):
        if ad not in self.yerler:
            return False
        if not self.yeriYenile(ad)[0]:
            return None
        return self.yerler[ad].musait_mi(plaka)

    def parkYeriniDoldur(self, ad):
        yer = ParkYeri(ad, ParkYeri.DOLU)
        if not self.yeriKaydet(yer):
            self.yeriGoster(yer)
            self.ekraniYenile()

    def parkYeriniBosalt(self, ad):
        tamam, baska_arac = oku(lambda: arac_deposu.yerde_arac_var_mi(ad))
        if not tamam or baska_arac:
            return False
        return self.yeriKaydet(ParkYeri(ad))

    def rezervasyonuKaldir(self, plaka):
        ad = self.rezerveYeri(plaka)
        return ad if ad and self.yeriKaydet(ParkYeri(ad)) else None


    def parkTiklandi(self, ad):
        tamam, arac_var = self.yeriYenile(ad)
        if not tamam:
            return
        if arac_var:
            self.doluYerBilgisi(ad)
            return

        yer = self.yerler[ad]
        if yer.durum == ParkYeri.BOS:
            self.bosYerIslemleri(ad)
        elif yer.durum == ParkYeri.REZERVE:
            if onayla("Rezervasyon", f"{ad} rezervasyonu iptal edilsin mi?\n{yer.aciklama}"):
                self.yeriKaydet(ParkYeri(ad))
        elif onayla(f"Park Yeri {ad}", "Bu yer elle dolu işaretlenmiş. Boşaltılsın mı?"):
            self.yeriKaydet(ParkYeri(ad))

    def doluYerBilgisi(self, ad):
        tamam, araclar = oku(lambda: arac_deposu.yerdeki_araclar(ad))
        if tamam:
            satirlar = self.arac_bilgileri(araclar[0]) if araclar else []
            bilgi(f"Park Yeri {ad}", "Boşaltmak için araç çıkışı yapın.", satirlar)

    def bosYerIslemleri(self, ad):
        secim = secenek_sor(f"Park Yeri {ad}", "Bu yer boş. Ne yapmak istiyorsunuz?",
                            ["Rezerve Et", "Dolu İşaretle"])
        if secim == 0:
            self.rezerveEt(ad)
        elif secim == 1:
            self.yeriKaydet(ParkYeri(ad, ParkYeri.DOLU, manuel=True))

    def rezerveEt(self, ad):
        plaka = metin_sor(f"{ad} Rezervasyonu", "Plaka:")
        if plaka is None:
            return
        plaka = plaka_bicimle(plaka)
        if not plaka:
            uyari("Eksik Bilgi", "Rezervasyon için plaka gerekli.")
            return
        if self.rezerveYeri(plaka):
            uyari("Mükerrer Rezervasyon", f"Bu plakaya {self.rezerveYeri(plaka)} zaten ayrılmış.")
            return
        tamam, sonuc = oku(arac_deposu.listele)
        if not tamam:
            return
        if any(arac.plakasi(plaka) for arac in sonuc[0]):
            uyari("Araç İçeride", "Bu plakalı araç zaten otoparkta.")
            return
        if not plaka_onayla(plaka):
            return
        kisi = metin_sor(f"{ad} Rezervasyonu", "Ad Soyad (isteğe bağlı):")
        if kisi and not ad_gecerli(kisi):
            ad_uyarisi("Ad soyad")
        elif kisi is not None:
            self.yeriKaydet(ParkYeri(ad, ParkYeri.REZERVE, plaka, kisi))
