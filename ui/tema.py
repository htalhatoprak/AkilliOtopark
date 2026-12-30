import re
from pathlib import Path

from PyQt5.QtGui import QColor, QPalette
from PyQt5.QtWidgets import QApplication, QWidget

ARKAPLAN = {
    "white": "#1E293B", "#ffffff": "#1E293B", "#f8fafc": "#172033",
    "#f1f5f9": "#0F172A", "#f0f9ff": "#172554", "#e2e8f0": "#334155",
    "#cbd5e1": "#475569", "#dbeafe": "#1E3A5F", "#bae6fd": "#0C4A6E",
}
YAZI = {
    "black": "#F1F5F9", "#0f172a": "#F1F5F9", "#1e293b": "#F1F5F9",
    "#334155": "#E2E8F0", "#475569": "#CBD5E1", "#64748b": "#94A3B8",
    "#1e3a8a": "#93C5FD", "#1e40af": "#93C5FD", "#1d4ed8": "#93C5FD",
    "#2563eb": "#60A5FA", "#0c4a6e": "#7DD3FC", "#0f2d6a": "#93C5FD",
    "#153d8d": "#93C5FD", "#14532d": "#86EFAC", "#15803d": "#4ADE80",
    "#115e59": "#5EEAD4", "#0f766e": "#2DD4BF", "#450000": "#FCA5A5",
    "#610000": "#FCA5A5", "#751414": "#FCA5A5", "#810000": "#FCA5A5",
    "#8b1818": "#FCA5A5",
}
KENARLIK = {
    "white": "#334155", "#ffffff": "#334155", "#f1f5f9": "#334155",
    "#e2e8f0": "#334155", "#cbd5e1": "#475569", "#dbeafe": "#1E3A5F",
    "#bae6fd": "#0C4A6E",
}

_BILDIRIM = re.compile(r"([\w-]+)(\s*:\s*)([^;{}]+)")
_RENK = re.compile(r"#[0-9a-fA-F]{6}\b|\bwhite\b|\bblack\b", re.IGNORECASE)

TEMEL_STIL = """
QToolTip { background-color: #334155; color: #F1F5F9; border: 1px solid #475569; }
QLineEdit, QComboBox, QDateEdit, QSpinBox, QDoubleSpinBox {
    background-color: #0F172A; color: #F1F5F9;
    border: 1px solid #475569; border-radius: 6px; padding: 4px 8px;
}
QComboBox QAbstractItemView {
    background-color: #1E293B; color: #F1F5F9; selection-background-color: #2563EB;
}
QTableWidget {
    background-color: #1E293B; alternate-background-color: #172033;
    color: #F1F5F9; gridline-color: #334155;
}
QHeaderView::section, QTableCornerButton::section {
    background-color: #334155; color: #F1F5F9; border: 1px solid #475569;
}
"""


IKONLAR = Path(__file__).parent.joinpath("ikonlar").as_posix()

OK_STILI = """
QComboBox::drop-down, QDateEdit::drop-down {
    subcontrol-origin: padding; subcontrol-position: center right; width: 28px; border: none;
}
QComboBox::down-arrow, QDateEdit::down-arrow {
    image: url("KLASOR/ok_TEMA.png"); width: 12px; height: 12px;
}
QSpinBox::up-button, QDoubleSpinBox::up-button {
    subcontrol-origin: border; subcontrol-position: top right; width: 26px; border: none;
}
QSpinBox::down-button, QDoubleSpinBox::down-button {
    subcontrol-origin: border; subcontrol-position: bottom right; width: 26px; border: none;
}
QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {
    image: url("KLASOR/yukari_TEMA.png"); width: 10px; height: 10px;
}
QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {
    image: url("KLASOR/ok_TEMA.png"); width: 10px; height: 10px;
}
"""

PENCERE_STILI = """
QDialog { background-color: #F8FAFC; }
QDialog QLabel { color: #1E293B; font-size: 13px; background: transparent; border: none; }
QDialog QLabel#labelDuzenleBaslik, QDialog QLabel#labelOdemeBaslik { font-size: 18px; font-weight: bold; }
QDialog QLabel#labelGirisSaati, QDialog QLabel#labelOdemeToplam {
    color: #1D4ED8; background-color: #DBEAFE; border-radius: 6px; padding: 8px 12px;
}
QDialog QLineEdit, QDialog QComboBox {
    background-color: white; color: #1E293B; border: 1px solid #CBD5E1;
    border-radius: 6px; padding: 8px 10px; font-size: 13px;
}
QDialog QLineEdit:focus, QDialog QComboBox:focus { border: 1px solid #38BDF8; }
QDialog QComboBox QAbstractItemView {
    background-color: white; color: #1E293B; border: 1px solid #CBD5E1;
    selection-background-color: #2563EB; selection-color: white;
}
QDialog QTableWidget {
    background-color: white; alternate-background-color: #F8FAFC; color: #1E293B;
    border: 1px solid #CBD5E1; font-size: 13px;
}
QDialog QHeaderView::section {
    background-color: #E2E8F0; color: #334155; padding: 8px; border: none;
    font-size: 13px; font-weight: bold;
}
QDialog QPushButton {
    background-color: #2563EB; color: white; border: 1px solid #2563EB; border-radius: 6px;
    padding: 9px 20px; font-size: 13px; font-weight: bold;
}
QDialog QPushButton:hover { background-color: #1D4ED8; }
QDialog QPushButton:pressed { background-color: #1E40AF; }
QDialog QPushButton[gorunum="ikincil"] {
    background-color: #E2E8F0; color: #334155; border: 1px solid #CBD5E1;
}
QDialog QPushButton[gorunum="ikincil"]:hover { background-color: #CBD5E1; }
QDialog QPushButton[gorunum="tehlike"] { background-color: #DC2626; border: 1px solid #DC2626; }
QDialog QPushButton[gorunum="tehlike"]:hover { background-color: #B91C1C; }
QDialog QPushButton:focus { border: 2px solid #38BDF8; }
"""


def koyu_stile_cevir(stil):
    stil = re.sub(r"/\*.*?\*/", "", stil, flags=re.DOTALL)

    def bildirim(m):
        ozellik = m.group(1).lower()
        if "background" in ozellik:
            tablo = ARKAPLAN
        elif ozellik.startswith(("border", "gridline")):
            tablo = KENARLIK
        elif ozellik in ("color", "selection-color"):
            tablo = YAZI
        else:
            return m.group(0)
        deger = _RENK.sub(lambda r: tablo.get(r.group(0).lower(), r.group(0)), m.group(3))
        return m.group(1) + m.group(2) + deger

    return _BILDIRIM.sub(bildirim, stil)


def _koyu_palet():
    palet = QPalette()
    renkler = {
        QPalette.Window: "#0F172A", QPalette.WindowText: "#E2E8F0",
        QPalette.Base: "#1E293B", QPalette.AlternateBase: "#172033",
        QPalette.Text: "#F1F5F9", QPalette.Button: "#334155",
        QPalette.ButtonText: "#F1F5F9", QPalette.Highlight: "#2563EB",
        QPalette.HighlightedText: "#FFFFFF", QPalette.ToolTipBase: "#334155",
        QPalette.ToolTipText: "#F1F5F9",
    }
    for rol, renk in renkler.items():
        palet.setColor(rol, QColor(renk))
    for rol in (QPalette.WindowText, QPalette.Text, QPalette.ButtonText):
        palet.setColor(QPalette.Disabled, rol, QColor("#64748B"))
    return palet


def uygulama_temasi(koyu):
    app = QApplication.instance()
    if app.property("ilkStil") is None:
        app.setProperty("ilkStil", app.style().objectName())

    app.setStyle("Fusion" if koyu else app.property("ilkStil"))
    app.setPalette(_koyu_palet() if koyu else app.style().standardPalette())
    oklar = OK_STILI.replace("KLASOR", IKONLAR).replace("TEMA", "koyu" if koyu else "acik")
    pencereler = koyu_stile_cevir(PENCERE_STILI) if koyu else PENCERE_STILI
    app.setStyleSheet((TEMEL_STIL if koyu else "") + oklar + pencereler)


def temayi_uygula(pencere, koyu):
    uygulama_temasi(koyu)

    for widget in [pencere] + pencere.findChildren(QWidget):
        if widget.property("durum") is not None:
            continue
        ilk = widget.property("acikStil")
        if ilk is None:
            ilk = widget.styleSheet()
            if not ilk:
                continue
            widget.setProperty("acikStil", ilk)
        widget.setStyleSheet(koyu_stile_cevir(ilk) if koyu else ilk)


def grafigi_boya(figur, koyu):
    zemin = "#1E293B" if koyu else "white"
    yazi = "#E2E8F0" if koyu else "black"
    figur.set_facecolor(zemin)
    for ax in figur.axes:
        ax.set_facecolor(zemin)
        ax.title.set_color(yazi)
        ax.xaxis.label.set_color(yazi)
        ax.yaxis.label.set_color(yazi)
        ax.tick_params(colors=yazi)
        for cizgi in ax.spines.values():
            cizgi.set_edgecolor("#475569" if koyu else "black")
        for metin in ax.texts:
            if not metin.get_text().endswith("%"):
                metin.set_color(yazi)
        for dilim in ax.patches:
            if type(dilim).__name__ == "Wedge":
                dilim.set_edgecolor(zemin)
