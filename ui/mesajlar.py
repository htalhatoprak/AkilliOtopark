from html import escape

from PyQt5.QtCore import QRectF, Qt
from PyQt5.QtGui import QColor, QFont, QFontMetrics, QPainter, QPixmap
from PyQt5.QtWidgets import QInputDialog, QMessageBox, QPushButton
from pymongo.errors import DuplicateKeyError, PyMongoError

from models.dogrulama import plaka_gecerli, yabanci_plaka_olabilir

SIMGELER = {"bilgi": ("i", "#2563EB"), "basari": ("✓", "#16A34A"), "uyari": ("!", "#D97706"),
            "hata": ("✕", "#DC2626"), "soru": ("?", "#0F766E")}


def _simge_ciz(tur, boyut=44):
    simge, renk = SIMGELER[tur]
    resim = QPixmap(boyut * 2, boyut * 2)
    resim.setDevicePixelRatio(2)
    resim.fill(Qt.transparent)
    boya = QPainter(resim)
    boya.setRenderHint(QPainter.Antialiasing)
    boya.setBrush(QColor(renk))
    boya.setPen(Qt.NoPen)
    boya.drawEllipse(0, 0, boyut, boyut)
    yazi = QFont()
    yazi.setPixelSize(boyut // 2)
    yazi.setBold(True)
    boya.setFont(yazi)
    boya.setPen(QColor("white"))
    boya.drawText(QRectF(0, 0, boyut, boyut), Qt.AlignCenter, simge)
    boya.end()
    return resim


def _yazi_genisligi(buton):
    yazi = QFont(buton.font())
    yazi.setPixelSize(13)
    yazi.setBold(True)
    return QFontMetrics(yazi).horizontalAdvance(buton.text())


def _icerik(baslik, metin, satirlar):
    html = f"<p style='font-size:16px; font-weight:bold; margin-bottom:8px'>{escape(baslik)}</p>"
    if satirlar:
        html += "<table cellpadding='3' style='margin-top:8px; margin-left:-3px'>" + "".join(
            f"<tr><td>{escape(etiket)}</td><td>&nbsp;&nbsp;<b>{escape(str(deger))}</b></td></tr>"
            for etiket, deger in satirlar) + "</table>"
    if metin:
        html += "<p>" + escape(metin).replace("\n", "<br>") + "</p>"
    return html


def _kutu_goster(tur, baslik, metin, butonlar, satirlar=()):
    kutu = QMessageBox()
    kutu.setWindowTitle(baslik)
    kutu.setIconPixmap(_simge_ciz(tur))
    kutu.setTextFormat(Qt.RichText)
    kutu.setText(_icerik(baslik, metin, satirlar))
    eklenenler = []
    for yazi, gorunum in butonlar:
        buton = QPushButton(yazi)
        buton.setProperty("gorunum", gorunum)
        kutu.addButton(buton, QMessageBox.ActionRole)
        buton.setMinimumWidth(max(110, _yazi_genisligi(buton) + 50))
        buton.setCursor(Qt.PointingHandCursor)
        eklenenler.append(buton)
    kutu.layout().setContentsMargins(22, 20, 22, 18)
    kutu.setDefaultButton(eklenenler[-1])
    kutu.setEscapeButton(eklenenler[-1])
    kutu.exec_()
    return eklenenler.index(kutu.clickedButton())


def bilgi(baslik, metin="", satirlar=()):
    _kutu_goster("bilgi", baslik, metin, [("Tamam", "birincil")], satirlar)


def basari(baslik, metin):
    _kutu_goster("basari", baslik, metin, [("Tamam", "birincil")])


def uyari(baslik, metin):
    _kutu_goster("uyari", baslik, metin, [("Tamam", "birincil")])


def hata_goster(baslik, metin):
    _kutu_goster("hata", baslik, metin, [("Tamam", "birincil")])


def onayla(baslik, metin, satirlar=(), evet="Evet", hayir="Hayır", tehlikeli=False):
    butonlar = [(evet, "tehlike" if tehlikeli else "birincil"), (hayir, "ikincil")]
    return _kutu_goster("soru", baslik, metin, butonlar, satirlar) == 0


def secenek_sor(baslik, metin, secenekler):
    secim = _kutu_goster("soru", baslik, metin,
                         [(s, "birincil") for s in secenekler] + [("Vazgeç", "ikincil")])
    return secim if secim < len(secenekler) else None


def metin_sor(baslik, etiket):
    pencere = QInputDialog()
    pencere.setWindowFlag(Qt.WindowContextHelpButtonHint, False)
    pencere.setWindowTitle(baslik)
    pencere.setLabelText(etiket)
    pencere.setOkButtonText("Tamam")
    pencere.setCancelButtonText("Vazgeç")
    pencere.resize(400, pencere.sizeHint().height())
    pencere.layout().setContentsMargins(22, 20, 22, 18)
    for buton in pencere.findChildren(QPushButton):
        if buton.text() == "Vazgeç":
            buton.setProperty("gorunum", "ikincil")
            buton.style().unpolish(buton)
            buton.style().polish(buton)
    return pencere.textValue().strip() if pencere.exec_() else None


def plaka_onayla(plaka):
    if plaka_gecerli(plaka):
        return True
    if not yabanci_plaka_olabilir(plaka):
        uyari("Geçersiz Plaka", f"'{plaka}' geçerli bir plaka değil. Örnek: 16 ABC 123")
        return False
    return onayla("Yabancı Plaka", f"'{plaka}' Türk plaka biçimine uymuyor. "
                                   "Yabancı plaka olarak kaydedilsin mi?")


def ad_uyarisi(alan):
    uyari("Geçersiz Ad", f"{alan} yalnızca harflerden oluşmalı ve en az 2 harf içermelidir.")


def yaz(islem):
    try:
        islem()
        return True
    except DuplicateKeyError:
        uyari("Kayıt Hatası", "Bu plaka veya park yeri veritabanında zaten kayıtlı.")
    except PyMongoError as hata:
        uyari("Kayıt Hatası", f"Veritabanına kaydedilemedi:\n{hata}")
    return False


def oku(islem):
    try:
        return True, islem()
    except PyMongoError as hata:
        uyari("Bağlantı Hatası",
              f"Veritabanından okunamadı. MongoDB hizmetini kontrol edin.\n{hata}")
        return False, None
