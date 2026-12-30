from database.depolar import ayar_deposu
from models.ayarlar import VARSAYILAN
from models.dogrulama import ad_gecerli, telefon_gecerli
from ui.mesajlar import ad_uyarisi, basari, uyari, yaz


class AyarlarController:
    def __init__(self, ui, kaydedilince):
        self.ui = ui
        self.kaydedilince = kaydedilince
        self.veri = {**VARSAYILAN, **ayar_deposu.getir()}

        self.metin_alanlari = {"otopark_adi": ui.lineOtoparkAdi, "telefon": ui.lineIsletmeTelefon,
                               "adres": ui.lineOtoparkAdres, "yetkili": ui.lineYetkiliKisi}
        self.ucret_alanlari = {"ilk_saat": ui.spinIlkSaat, "sonraki_saat": ui.spinSonrakiSaat,
                               "gunluk_maksimum": ui.spinGunlukMaksimum}
        self.katsayi_alanlari = {"Otomobil": ui.spinOtomobilKatsayi, "Motosiklet": ui.spinMotosikletKatsayi,
                                 "Kamyonet": ui.spinKamyonetKatsayi, "Kamyon": ui.spinKamyonKatsayi}
        self.abonelik_alanlari = {"Aylık": ui.spinAylikUcret, "3 Aylık": ui.spinUcAylikUcret,
                                  "6 Aylık": ui.spinAltiAylikUcret, "Yıllık": ui.spinYillikUcret}
        self.secim_alanlari = {"tema": ui.comboTema, "varsayilan_ekran": ui.comboVarsayilanEkran}

        self.formaYaz(self.veri)
        ui.btnKaydet.clicked.connect(self.kaydet)
        ui.btnVarsayilan.clicked.connect(self.varsayilanYukle)

    def formaYaz(self, veri):
        for ad, alan in self.metin_alanlari.items():
            alan.setText(veri[ad])
        for ad, alan in self.ucret_alanlari.items():
            alan.setValue(float(veri[ad]))
        for tur, alan in self.katsayi_alanlari.items():
            alan.setValue(float(veri["katsayilar"].get(tur, 1)))
        for tur, alan in self.abonelik_alanlari.items():
            alan.setValue(float(veri["abonelik"].get(tur, VARSAYILAN["abonelik"][tur])))
        for ad, alan in self.secim_alanlari.items():
            alan.setCurrentText(veri[ad])

    def formdanOku(self):
        veri = {ad: alan.text().strip() for ad, alan in self.metin_alanlari.items()}
        veri.update({ad: alan.value() for ad, alan in self.ucret_alanlari.items()})
        veri["katsayilar"] = {tur: alan.value() for tur, alan in self.katsayi_alanlari.items()}
        veri["abonelik"] = {tur: alan.value() for tur, alan in self.abonelik_alanlari.items()}
        veri.update({ad: alan.currentText() for ad, alan in self.secim_alanlari.items()})
        return veri

    def kaydet(self):
        yeni = self.formdanOku()
        if not yeni["otopark_adi"]:
            uyari("Eksik Bilgi", "Otopark adı boş bırakılamaz.")
            return
        if yeni["telefon"] and not telefon_gecerli(yeni["telefon"]):
            uyari("Geçersiz Telefon", "İşletme telefonu 0 ile başlayan 11 haneli olmalıdır.")
            return
        if yeni["yetkili"] and not ad_gecerli(yeni["yetkili"]):
            ad_uyarisi("Yetkili kişi")
            return
        if yeni["gunluk_maksimum"] <= 0 or yeni["gunluk_maksimum"] < yeni["ilk_saat"]:
            uyari("Geçersiz Ücret",
                  "Günlük ücret üst sınırı 0 olamaz ve ilk saat ücretinden düşük olamaz.")
            return
        if yaz(lambda: ayar_deposu.kaydet(yeni)):
            self.veri = yeni
            self.kaydedilince(yeni)
            basari("Kaydedildi", "Ayarlar kaydedildi.")

    def varsayilanYukle(self):
        isletme = {ad: alan.text() for ad, alan in self.metin_alanlari.items()}
        self.formaYaz({**VARSAYILAN, **isletme})
