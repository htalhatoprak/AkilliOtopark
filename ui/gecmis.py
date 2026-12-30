from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Gecmis(object):
    def setupUi(self, Gecmis):
        Gecmis.setObjectName("Gecmis")
        Gecmis.resize(1024, 696)
        Gecmis.setStyleSheet("QWidget {\n"
"    background-color: #F1F5F9;\n"
"    color: #1E293B;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QLabel#labelBaslik {\n"
"    color: #1E293B;\n"
"    font-size: 22pt;\n"
"    font-weight: bold;\n"
"    background-color: transparent;\n"
"}\n"
"QLabel#labelSirala {\n"
"    background-color: #F8FAFC;\n"
"    color: #1E293B;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 6px;\n"
"    padding: 6px;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QFrame#frameFiltreler {\n"
"    background-color: #F8FAFC;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 5px;\n"
"    padding: 6px 8px;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QDateEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 5px;\n"
"    padding: 6px;\n"
"}\n"
"\n"
"QPushButton#btnFiltrele {\n"
"    background-color: #2563EB;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 5px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#btnFiltrele:hover {\n"
"    background-color: #1D4ED8;\n"
"}\n"
"\n"
"QPushButton#btnFiltreTemizle {\n"
"    background-color: #E2E8F0;\n"
"    color: #334155;\n"
"    border: none;\n"
"    border-radius: 5px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#btnFiltreTemizle:hover {\n"
"    background-color: #CBD5E1;\n"
"}\n"
"QComboBox#comboSirala {\n"
"    background-color: white;\n"
"    color: #1E293B;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 5px;\n"
"    padding: 6px 8px;\n"
"    min-height: 22px;\n"
"}\n"
"\n"
"QComboBox#comboSirala:hover {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QComboBox#comboSirala:focus {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QComboBox#comboSirala::drop-down {\n"
"    border: none;\n"
"    width: 25px;\n"
"}\n"
"\n"
"QComboBox#comboSirala QAbstractItemView {\n"
"    background-color: white;\n"
"    color: #1E293B;\n"
"    selection-background-color: #DBEAFE;\n"
"    selection-color: #1E293B;\n"
"    border: 1px solid #CBD5E1;\n"
"    outline: none;\n"
"}\n"
"\n"
"QTableWidget#tableGecmis {\n"
"    background-color: white;\n"
"    alternate-background-color: #F8FAFC;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 6px;\n"
"    gridline-color: #E2E8F0;\n"
"    selection-background-color: #DBEAFE;\n"
"    selection-color: #1E293B;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #1E293B;\n"
"    color: white;\n"
"    padding: 10px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.verticalLayout = QtWidgets.QVBoxLayout(Gecmis)
        self.verticalLayout.setObjectName("verticalLayout")
        self.labelBaslik = QtWidgets.QLabel(Gecmis)
        font = QtGui.QFont()
        font.setFamily("Segoe UI")
        font.setPointSize(22)
        font.setBold(True)
        font.setWeight(75)
        self.labelBaslik.setFont(font)
        self.labelBaslik.setStyleSheet("QLabel {\n"
"    color: #1E293B;\n"
"    font-size: 22pt;\n"
"    font-weight: bold;\n"
"    background-color: transparent;\n"
"}")
        self.labelBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.labelBaslik.setObjectName("labelBaslik")
        self.verticalLayout.addWidget(self.labelBaslik)
        self.frameFiltreler = QtWidgets.QFrame(Gecmis)
        self.frameFiltreler.setStyleSheet("QFrame {\n"
"    background-color: #F8FAFC;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 8px;\n"
"}")
        self.frameFiltreler.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameFiltreler.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameFiltreler.setObjectName("frameFiltreler")
        self.gridLayout_5 = QtWidgets.QGridLayout(self.frameFiltreler)
        self.gridLayout_5.setObjectName("gridLayout_5")
        self.gridLayout_4 = QtWidgets.QGridLayout()
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.labelPlakaAra = QtWidgets.QLabel(self.frameFiltreler)
        self.labelPlakaAra.setObjectName("labelPlakaAra")
        self.gridLayout_4.addWidget(self.labelPlakaAra, 0, 0, 1, 1)
        self.labelAracSahibiAra = QtWidgets.QLabel(self.frameFiltreler)
        self.labelAracSahibiAra.setObjectName("labelAracSahibiAra")
        self.gridLayout_4.addWidget(self.labelAracSahibiAra, 0, 3, 1, 1)
        self.txtPlakaAra = QtWidgets.QLineEdit(self.frameFiltreler)
        self.txtPlakaAra.setObjectName("txtPlakaAra")
        self.gridLayout_4.addWidget(self.txtPlakaAra, 0, 1, 1, 1)
        self.dateBaslangic = QtWidgets.QDateEdit(self.frameFiltreler)
        self.dateBaslangic.setCalendarPopup(True)
        self.dateBaslangic.setObjectName("dateBaslangic")
        self.gridLayout_4.addWidget(self.dateBaslangic, 1, 1, 1, 1)
        self.labelBaslangicTarihi = QtWidgets.QLabel(self.frameFiltreler)
        self.labelBaslangicTarihi.setObjectName("labelBaslangicTarihi")
        self.gridLayout_4.addWidget(self.labelBaslangicTarihi, 1, 0, 1, 1)
        self.txtAracSahibiAra = QtWidgets.QLineEdit(self.frameFiltreler)
        self.txtAracSahibiAra.setObjectName("txtAracSahibiAra")
        self.gridLayout_4.addWidget(self.txtAracSahibiAra, 0, 4, 1, 1)
        self.btnFiltreTemizle = QtWidgets.QPushButton(self.frameFiltreler)
        self.btnFiltreTemizle.setMinimumSize(QtCore.QSize(110, 35))
        self.btnFiltreTemizle.setObjectName("btnFiltreTemizle")
        self.gridLayout_4.addWidget(self.btnFiltreTemizle, 1, 6, 1, 1)
        self.labelBitisTarihi = QtWidgets.QLabel(self.frameFiltreler)
        self.labelBitisTarihi.setObjectName("labelBitisTarihi")
        self.gridLayout_4.addWidget(self.labelBitisTarihi, 1, 3, 1, 1)
        self.btnFiltrele = QtWidgets.QPushButton(self.frameFiltreler)
        self.btnFiltrele.setMinimumSize(QtCore.QSize(110, 35))
        self.btnFiltrele.setObjectName("btnFiltrele")
        self.gridLayout_4.addWidget(self.btnFiltrele, 1, 5, 1, 1)
        self.dateBitis = QtWidgets.QDateEdit(self.frameFiltreler)
        self.dateBitis.setCalendarPopup(True)
        self.dateBitis.setObjectName("dateBitis")
        self.gridLayout_4.addWidget(self.dateBitis, 1, 4, 1, 1)
        self.labelSirala = QtWidgets.QLabel(self.frameFiltreler)
        self.labelSirala.setObjectName("labelSirala")
        self.gridLayout_4.addWidget(self.labelSirala, 2, 0, 1, 1)
        self.comboSirala = QtWidgets.QComboBox(self.frameFiltreler)
        self.comboSirala.setObjectName("comboSirala")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.comboSirala.addItem("")
        self.gridLayout_4.addWidget(self.comboSirala, 2, 1, 1, 1)
        self.gridLayout_5.addLayout(self.gridLayout_4, 0, 0, 1, 1)
        self.verticalLayout.addWidget(self.frameFiltreler)
        self.tableGecmis = QtWidgets.QTableWidget(Gecmis)
        self.tableGecmis.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.tableGecmis.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableGecmis.setShowGrid(False)
        self.tableGecmis.setObjectName("tableGecmis")
        self.tableGecmis.setColumnCount(8)
        self.tableGecmis.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableGecmis.setHorizontalHeaderItem(7, item)
        self.verticalLayout.addWidget(self.tableGecmis)

        self.retranslateUi(Gecmis)
        QtCore.QMetaObject.connectSlotsByName(Gecmis)

    def retranslateUi(self, Gecmis):
        _translate = QtCore.QCoreApplication.translate
        Gecmis.setWindowTitle(_translate("Gecmis", "Form"))
        self.labelBaslik.setText(_translate("Gecmis", "Araç Geçmişi"))
        self.labelPlakaAra.setText(_translate("Gecmis", "Plaka: "))
        self.labelAracSahibiAra.setText(_translate("Gecmis", "Araç Sahibi:"))
        self.txtPlakaAra.setPlaceholderText(_translate("Gecmis", "Plaka giriniz..."))
        self.dateBaslangic.setDisplayFormat(_translate("Gecmis", "dd.MM.yyyy"))
        self.labelBaslangicTarihi.setText(_translate("Gecmis", "Başlangıç Tarihi: "))
        self.txtAracSahibiAra.setPlaceholderText(_translate("Gecmis", "Araç sahibi giriniz..."))
        self.btnFiltreTemizle.setText(_translate("Gecmis", "Filtreleri Temizle"))
        self.labelBitisTarihi.setText(_translate("Gecmis", "Bitiş Tarihi: "))
        self.btnFiltrele.setText(_translate("Gecmis", "Filtrele"))
        self.dateBitis.setDisplayFormat(_translate("Gecmis", "dd.MM.yyyy"))
        self.labelSirala.setText(_translate("Gecmis", "Sıralama:"))
        self.comboSirala.setItemText(0, _translate("Gecmis", "Varsayılan Sıralama"))
        self.comboSirala.setItemText(1, _translate("Gecmis", "Giriş Tarihi (En Yeni)"))
        self.comboSirala.setItemText(2, _translate("Gecmis", "Giriş Tarihi (En Eski)"))
        self.comboSirala.setItemText(3, _translate("Gecmis", "Plaka (0-9)"))
        self.comboSirala.setItemText(4, _translate("Gecmis", "Plaka (9-0)"))
        self.comboSirala.setItemText(5, _translate("Gecmis", "Araç Sahibi (A-Z)"))
        self.comboSirala.setItemText(6, _translate("Gecmis", "Araç Sahibi (Z-A)"))
        self.comboSirala.setItemText(7, _translate("Gecmis", "Ücret (Artan)"))
        self.comboSirala.setItemText(8, _translate("Gecmis", "Ücret (Azalan)"))
        item = self.tableGecmis.horizontalHeaderItem(0)
        item.setText(_translate("Gecmis", "Plaka"))
        item = self.tableGecmis.horizontalHeaderItem(1)
        item.setText(_translate("Gecmis", "Araç Sahibi"))
        item = self.tableGecmis.horizontalHeaderItem(2)
        item.setText(_translate("Gecmis", "Araç Türü"))
        item = self.tableGecmis.horizontalHeaderItem(3)
        item.setText(_translate("Gecmis", "Park Yeri"))
        item = self.tableGecmis.horizontalHeaderItem(4)
        item.setText(_translate("Gecmis", "Giriş Saati"))
        item = self.tableGecmis.horizontalHeaderItem(5)
        item.setText(_translate("Gecmis", "Çıkış Saati"))
        item = self.tableGecmis.horizontalHeaderItem(6)
        item.setText(_translate("Gecmis", "Park Süresi"))
        item = self.tableGecmis.horizontalHeaderItem(7)
        item.setText(_translate("Gecmis", "Ücret (TL)"))
