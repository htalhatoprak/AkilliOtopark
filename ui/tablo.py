from PyQt5.QtWidgets import QTableWidget, QTableWidgetItem


class SecimTemizleyenTablo(QTableWidget):
    def mousePressEvent(self, event):
        super().mousePressEvent(event)
        if self.itemAt(event.pos()) is None:
            self.secimiKaldir()

    def secimiKaldir(self):
        self.clearSelection()
        self.setCurrentItem(None)


def satiri_yaz(tablo, satir, bilgiler):
    for sutun, bilgi in enumerate(bilgiler):
        tablo.setItem(satir, sutun, QTableWidgetItem(str(bilgi)))


def satir_ekle(tablo, bilgiler):
    satir = tablo.rowCount()
    tablo.insertRow(satir)
    satiri_yaz(tablo, satir, bilgiler)
