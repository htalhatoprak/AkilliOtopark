from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Aboneler(object):
    def setupUi(self, Aboneler):
        Aboneler.setObjectName("Aboneler")
        Aboneler.resize(1036, 851)
        Aboneler.setStyleSheet("QWidget#Aboneler {\n"
"    background-color: #F1F5F9;\n"
"    font-family: \"Segoe UI\";\n"
"    color: #1E293B;\n"
"}\n"
"\n"
"QLabel#labelBaslik {\n"
"    color: #1E293B;\n"
"    font-size: 22pt;\n"
"    font-weight: bold;\n"
"    padding: 10px 5px;\n"
"}\n"
"\n"
"QFrame#frame {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QLabel {\n"
"    color: #475569;\n"
"    font-size: 10pt;\n"
"    font-weight: 600;\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"QLineEdit {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 6px;\n"
"    padding: 9px;\n"
"    color: #1E293B;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QComboBox {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 6px;\n"
"    padding: 8px;\n"
"    color: #1E293B;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QComboBox:focus {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QDateEdit {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 6px;\n"
"    padding: 8px;\n"
"    color: #1E293B;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QDateEdit:focus {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QPushButton {\n"
"    background-color: #2563EB;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 10px 18px;\n"
"    font-size: 10pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#btnAboneEkle {\n"
"    background-color: #16A34A;\n"
"}\n"
"\n"
"QPushButton#btnAboneEkle:hover {\n"
"    background-color: #15803D;\n"
"}\n"
"\n"
"QPushButton#btnAboneEkle:pressed {\n"
"    background-color: #14532D;\n"
"}\n"
"\n"
"QPushButton#btnAboneGuncelle {\n"
"    background-color: #2563EB;\n"
"}\n"
"\n"
"QPushButton#btnAboneGuncelle:hover {\n"
"    background-color: #153d8d ;\n"
"}\n"
"\n"
"QPushButton#btnAboneGuncelle:pressed {\n"
"    background-color: #0f2d6a;\n"
"}\n"
"\n"
"QPushButton#btnAboneYenile {\n"
"    background-color: #0F766E;\n"
"}\n"
"\n"
"QPushButton#btnAboneYenile:hover {\n"
"    background-color: #115E59;\n"
"}\n"
"\n"
"QPushButton#btnOdemeGecmisi {\n"
"    background-color: #7C3AED;\n"
"}\n"
"\n"
"QPushButton#btnOdemeGecmisi:hover {\n"
"    background-color: #6D28D9;\n"
"}\n"
"\n"
"QPushButton#btnAboneSil {\n"
"    background-color: #DC2626;\n"
"}\n"
"\n"
"QPushButton#btnAboneSil:hover {\n"
"    background-color: #8b1818;\n"
"}\n"
"\n"
"QPushButton#btnAboneSil:pressed {\n"
"    background-color: #751414;\n"
"}\n"
"\n"
"QPushButton#btnAboneTemizle {\n"
"    background-color: #64748B;\n"
"}\n"
"\n"
"QPushButton#btnAboneTemizle:hover {\n"
"    background-color: #475569;\n"
"}\n"
"\n"
"QPushButton#btnAboneTemizle:pressed {\n"
"    background-color: #334155;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    padding-top: 11px;\n"
"    padding-bottom: 9px;\n"
"}")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(Aboneler)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setSpacing(5)
        self.verticalLayout.setObjectName("verticalLayout")
        self.labelBaslik = QtWidgets.QLabel(Aboneler)
        self.labelBaslik.setObjectName("labelBaslik")
        self.verticalLayout.addWidget(self.labelBaslik)
        self.frame = QtWidgets.QFrame(Aboneler)
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.frame)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.gridLayout_2 = QtWidgets.QGridLayout()
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.lineAdSoyad = QtWidgets.QLineEdit(self.frame)
        self.lineAdSoyad.setObjectName("lineAdSoyad")
        self.gridLayout_2.addWidget(self.lineAdSoyad, 2, 0, 1, 1)
        self.label_2 = QtWidgets.QLabel(self.frame)
        self.label_2.setObjectName("label_2")
        self.gridLayout_2.addWidget(self.label_2, 0, 0, 1, 1)
        self.label_3 = QtWidgets.QLabel(self.frame)
        self.label_3.setObjectName("label_3")
        self.gridLayout_2.addWidget(self.label_3, 3, 0, 1, 1)
        self.labelBaslangicTarihi = QtWidgets.QLabel(self.frame)
        self.labelBaslangicTarihi.setObjectName("labelBaslangicTarihi")
        self.gridLayout_2.addWidget(self.labelBaslangicTarihi, 5, 0, 1, 1)
        self.lineTelefon = QtWidgets.QLineEdit(self.frame)
        self.lineTelefon.setObjectName("lineTelefon")
        self.gridLayout_2.addWidget(self.lineTelefon, 2, 1, 1, 1)
        self.dateBitis = QtWidgets.QDateEdit(self.frame)
        self.dateBitis.setEnabled(False)
        self.dateBitis.setCalendarPopup(True)
        self.dateBitis.setObjectName("dateBitis")
        self.gridLayout_2.addWidget(self.dateBitis, 6, 1, 1, 1)
        self.comboAbonelikTuru = QtWidgets.QComboBox(self.frame)
        self.comboAbonelikTuru.setObjectName("comboAbonelikTuru")
        self.comboAbonelikTuru.addItem("")
        self.comboAbonelikTuru.addItem("")
        self.comboAbonelikTuru.addItem("")
        self.comboAbonelikTuru.addItem("")
        self.comboAbonelikTuru.addItem("")
        self.gridLayout_2.addWidget(self.comboAbonelikTuru, 4, 1, 1, 1)
        self.dateBaslangic = QtWidgets.QDateEdit(self.frame)
        self.dateBaslangic.setCalendarPopup(True)
        self.dateBaslangic.setObjectName("dateBaslangic")
        self.gridLayout_2.addWidget(self.dateBaslangic, 6, 0, 1, 1)
        self.linePlaka = QtWidgets.QLineEdit(self.frame)
        self.linePlaka.setObjectName("linePlaka")
        self.gridLayout_2.addWidget(self.linePlaka, 4, 0, 1, 1)
        self.label_5 = QtWidgets.QLabel(self.frame)
        self.label_5.setObjectName("label_5")
        self.gridLayout_2.addWidget(self.label_5, 0, 1, 1, 1)
        self.labelAbonelikTuru = QtWidgets.QLabel(self.frame)
        self.labelAbonelikTuru.setObjectName("labelAbonelikTuru")
        self.gridLayout_2.addWidget(self.labelAbonelikTuru, 3, 1, 1, 1)
        self.labelBitisTarihi = QtWidgets.QLabel(self.frame)
        self.labelBitisTarihi.setObjectName("labelBitisTarihi")
        self.gridLayout_2.addWidget(self.labelBitisTarihi, 5, 1, 1, 1)
        self.gridLayout_3.addLayout(self.gridLayout_2, 0, 0, 1, 1)
        self.verticalLayout.addWidget(self.frame)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.btnAboneEkle = QtWidgets.QPushButton(Aboneler)
        self.btnAboneEkle.setObjectName("btnAboneEkle")
        self.horizontalLayout.addWidget(self.btnAboneEkle)
        self.btnAboneGuncelle = QtWidgets.QPushButton(Aboneler)
        self.btnAboneGuncelle.setObjectName("btnAboneGuncelle")
        self.horizontalLayout.addWidget(self.btnAboneGuncelle)
        self.btnAboneYenile = QtWidgets.QPushButton(Aboneler)
        self.btnAboneYenile.setObjectName("btnAboneYenile")
        self.horizontalLayout.addWidget(self.btnAboneYenile)
        self.btnOdemeGecmisi = QtWidgets.QPushButton(Aboneler)
        self.btnOdemeGecmisi.setObjectName("btnOdemeGecmisi")
        self.horizontalLayout.addWidget(self.btnOdemeGecmisi)
        self.btnAboneSil = QtWidgets.QPushButton(Aboneler)
        self.btnAboneSil.setObjectName("btnAboneSil")
        self.horizontalLayout.addWidget(self.btnAboneSil)
        self.btnAboneTemizle = QtWidgets.QPushButton(Aboneler)
        self.btnAboneTemizle.setObjectName("btnAboneTemizle")
        self.horizontalLayout.addWidget(self.btnAboneTemizle)
        self.verticalLayout.addLayout(self.horizontalLayout)
        self.lineAboneAra = QtWidgets.QLineEdit(Aboneler)
        self.lineAboneAra.setObjectName("lineAboneAra")
        self.verticalLayout.addWidget(self.lineAboneAra)
        self.tableAboneler = QtWidgets.QTableWidget(Aboneler)
        self.tableAboneler.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableAboneler.setAlternatingRowColors(True)
        self.tableAboneler.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.tableAboneler.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableAboneler.setColumnCount(7)
        self.tableAboneler.setObjectName("tableAboneler")
        self.tableAboneler.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        self.tableAboneler.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAboneler.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAboneler.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAboneler.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAboneler.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAboneler.setHorizontalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAboneler.setHorizontalHeaderItem(6, item)
        self.tableAboneler.horizontalHeader().setStretchLastSection(False)
        self.verticalLayout.addWidget(self.tableAboneler)
        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.retranslateUi(Aboneler)
        QtCore.QMetaObject.connectSlotsByName(Aboneler)

    def retranslateUi(self, Aboneler):
        _translate = QtCore.QCoreApplication.translate
        Aboneler.setWindowTitle(_translate("Aboneler", "Form"))
        self.labelBaslik.setText(_translate("Aboneler", "Abone Yönetimi"))
        self.label_2.setText(_translate("Aboneler", "Ad Soyad"))
        self.label_3.setText(_translate("Aboneler", "Plaka"))
        self.labelBaslangicTarihi.setText(_translate("Aboneler", "Başlangıç Tarihi"))
        self.dateBitis.setDisplayFormat(_translate("Aboneler", "dd.MM.yyyy"))
        self.comboAbonelikTuru.setItemText(0, _translate("Aboneler", "Abonelik Türü Seçiniz"))
        self.comboAbonelikTuru.setItemText(1, _translate("Aboneler", "Aylık"))
        self.comboAbonelikTuru.setItemText(2, _translate("Aboneler", "3 Aylık"))
        self.comboAbonelikTuru.setItemText(3, _translate("Aboneler", "6 Aylık"))
        self.comboAbonelikTuru.setItemText(4, _translate("Aboneler", "Yıllık"))
        self.dateBaslangic.setDisplayFormat(_translate("Aboneler", "dd.MM.yyyy"))
        self.label_5.setText(_translate("Aboneler", "Telefon"))
        self.labelAbonelikTuru.setText(_translate("Aboneler", "Abonelik Türü"))
        self.labelBitisTarihi.setText(_translate("Aboneler", "Bitiş Tarihi"))
        self.btnAboneEkle.setText(_translate("Aboneler", "Ekle"))
        self.btnAboneGuncelle.setText(_translate("Aboneler", "Güncelle"))
        self.btnAboneYenile.setText(_translate("Aboneler", "Yenile"))
        self.btnOdemeGecmisi.setText(_translate("Aboneler", "Ödeme Geçmişi"))
        self.btnAboneSil.setText(_translate("Aboneler", "Sil"))
        self.btnAboneTemizle.setText(_translate("Aboneler", "Temizle"))
        self.lineAboneAra.setPlaceholderText(_translate("Aboneler", "Plaka veya ad soyada göre ara..."))
        self.tableAboneler.setSortingEnabled(False)
        item = self.tableAboneler.horizontalHeaderItem(0)
        item.setText(_translate("Aboneler", "Ad Soyad"))
        item = self.tableAboneler.horizontalHeaderItem(1)
        item.setText(_translate("Aboneler", "Telefon"))
        item = self.tableAboneler.horizontalHeaderItem(2)
        item.setText(_translate("Aboneler", "Plaka"))
        item = self.tableAboneler.horizontalHeaderItem(3)
        item.setText(_translate("Aboneler", "Abonelik Türü"))
        item = self.tableAboneler.horizontalHeaderItem(4)
        item.setText(_translate("Aboneler", "Başlangıç Tarihi"))
        item = self.tableAboneler.horizontalHeaderItem(5)
        item.setText(_translate("Aboneler", "Bitiş Tarihi"))
        item = self.tableAboneler.horizontalHeaderItem(6)
        item.setText(_translate("Aboneler", "Durum"))
