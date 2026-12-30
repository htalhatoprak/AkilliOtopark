from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Araclar(object):
    def setupUi(self, Araclar):
        Araclar.setObjectName("Araclar")
        Araclar.resize(1094, 750)
        Araclar.setStyleSheet("QWidget#Araclar {\n"
"    background-color: #F1F5F9;\n"
"}")
        self.verticalLayout = QtWidgets.QVBoxLayout(Araclar)
        self.verticalLayout.setObjectName("verticalLayout")
        self.labelBaslik = QtWidgets.QLabel(Araclar)
        font = QtGui.QFont()
        font.setPointSize(20)
        font.setBold(True)
        font.setWeight(75)
        self.labelBaslik.setFont(font)
        self.labelBaslik.setObjectName("labelBaslik")
        self.verticalLayout.addWidget(self.labelBaslik)
        self.frame = QtWidgets.QFrame(Araclar)
        self.frame.setMinimumSize(QtCore.QSize(0, 220))
        self.frame.setStyleSheet("QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 12px;\n"
"}\n"
"QLineEdit, QComboBox {\n"
"    background-color: #F8FAFC;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 6px;\n"
"    padding: 8px;\n"
"    min-height: 25px;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"QLineEdit:focus, QComboBox:focus {\n"
"    border: 1px solid #38BDF8;\n"
"}\n"
"QLabel {\n"
"    color: #334155;\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"    background: transparent;\n"
"}")
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.formLayout = QtWidgets.QFormLayout()
        self.formLayout.setLabelAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.formLayout.setFormAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.formLayout.setContentsMargins(15, 10, 15, -1)
        self.formLayout.setHorizontalSpacing(20)
        self.formLayout.setVerticalSpacing(10)
        self.formLayout.setObjectName("formLayout")
        self.labelPlaka = QtWidgets.QLabel(self.frame)
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.labelPlaka.setFont(font)
        self.labelPlaka.setStyleSheet("color: #334155;")
        self.labelPlaka.setAlignment(QtCore.Qt.AlignBottom|QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft)
        self.labelPlaka.setObjectName("labelPlaka")
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.LabelRole, self.labelPlaka)
        self.labelAracSahibi = QtWidgets.QLabel(self.frame)
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.labelAracSahibi.setFont(font)
        self.labelAracSahibi.setStyleSheet("color: #334155;")
        self.labelAracSahibi.setAlignment(QtCore.Qt.AlignBottom|QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft)
        self.labelAracSahibi.setObjectName("labelAracSahibi")
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.LabelRole, self.labelAracSahibi)
        self.labelAracTuru = QtWidgets.QLabel(self.frame)
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.labelAracTuru.setFont(font)
        self.labelAracTuru.setStyleSheet("color: #334155;")
        self.labelAracTuru.setAlignment(QtCore.Qt.AlignBottom|QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft)
        self.labelAracTuru.setObjectName("labelAracTuru")
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.LabelRole, self.labelAracTuru)
        self.labelParkYeri = QtWidgets.QLabel(self.frame)
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.labelParkYeri.setFont(font)
        self.labelParkYeri.setStyleSheet("color: #334155;")
        self.labelParkYeri.setAlignment(QtCore.Qt.AlignBottom|QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft)
        self.labelParkYeri.setObjectName("labelParkYeri")
        self.formLayout.setWidget(3, QtWidgets.QFormLayout.LabelRole, self.labelParkYeri)
        self.txtAracSahibi = QtWidgets.QLineEdit(self.frame)
        self.txtAracSahibi.setObjectName("txtAracSahibi")
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.FieldRole, self.txtAracSahibi)
        self.txtPlaka = QtWidgets.QLineEdit(self.frame)
        self.txtPlaka.setObjectName("txtPlaka")
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.FieldRole, self.txtPlaka)
        self.comboAracTuru = QtWidgets.QComboBox(self.frame)
        self.comboAracTuru.setObjectName("comboAracTuru")
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.FieldRole, self.comboAracTuru)
        self.comboParkYeri = QtWidgets.QComboBox(self.frame)
        self.comboParkYeri.setObjectName("comboParkYeri")
        self.formLayout.setWidget(3, QtWidgets.QFormLayout.FieldRole, self.comboParkYeri)
        self.verticalLayout_2.addLayout(self.formLayout)
        self.verticalLayout.addWidget(self.frame)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.btnGirisYap = QtWidgets.QPushButton(Araclar)
        self.btnGirisYap.setMinimumSize(QtCore.QSize(0, 45))
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.btnGirisYap.setFont(font)
        self.btnGirisYap.setStyleSheet("QPushButton {\n"
"    background-color: #22C55E;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 10px 20px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #16A34A;\n"
"}")
        self.btnGirisYap.setObjectName("btnGirisYap")
        self.horizontalLayout.addWidget(self.btnGirisYap)
        self.btnDuzenle = QtWidgets.QPushButton(Araclar)
        self.btnDuzenle.setMinimumSize(QtCore.QSize(0, 45))
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.btnDuzenle.setFont(font)
        self.btnDuzenle.setStyleSheet("QPushButton {\n"
"    background-color: #2563EB;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 10px 20px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #1D4ED8;\n"
"}")
        self.btnDuzenle.setObjectName("btnDuzenle")
        self.horizontalLayout.addWidget(self.btnDuzenle)
        self.btnCikisYap = QtWidgets.QPushButton(Araclar)
        self.btnCikisYap.setMinimumSize(QtCore.QSize(0, 45))
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.btnCikisYap.setFont(font)
        self.btnCikisYap.setStyleSheet("QPushButton {\n"
"    background-color: #EF4444;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 10px 20px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #DC2626;\n"
"}")
        self.btnCikisYap.setObjectName("btnCikisYap")
        self.horizontalLayout.addWidget(self.btnCikisYap)
        self.verticalLayout.addLayout(self.horizontalLayout)
        self.txtAracAra = QtWidgets.QLineEdit(Araclar)
        self.txtAracAra.setStyleSheet("QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 6px;\n"
"    padding: 8px;\n"
"    font-size: 13px;\n"
"}")
        self.txtAracAra.setObjectName("txtAracAra")
        self.verticalLayout.addWidget(self.txtAracAra)
        self.tableAraclar = SecimTemizleyenTablo(Araclar)
        self.tableAraclar.setStyleSheet("QHeaderView::section {\n"
"    background-color: #E2E8F0;\n"
"    color: #334155;\n"
"    padding: 10px;\n"
"    border: none;\n"
"    border-right: 1px solid #CBD5E1;\n"
"    font-weight: bold;\n"
"}")
        self.tableAraclar.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableAraclar.setAlternatingRowColors(True)
        self.tableAraclar.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.tableAraclar.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableAraclar.setShowGrid(False)
        self.tableAraclar.setObjectName("tableAraclar")
        self.tableAraclar.setColumnCount(6)
        self.tableAraclar.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        self.tableAraclar.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAraclar.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAraclar.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAraclar.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAraclar.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableAraclar.setHorizontalHeaderItem(5, item)
        self.verticalLayout.addWidget(self.tableAraclar)

        self.retranslateUi(Araclar)
        QtCore.QMetaObject.connectSlotsByName(Araclar)

    def retranslateUi(self, Araclar):
        _translate = QtCore.QCoreApplication.translate
        Araclar.setWindowTitle(_translate("Araclar", "Form"))
        self.labelBaslik.setText(_translate("Araclar", "Araç Giriş / Çıkış İşlemleri"))
        self.labelPlaka.setText(_translate("Araclar", "Plaka: "))
        self.labelAracSahibi.setText(_translate("Araclar", "Araç Sahibi: "))
        self.labelAracTuru.setText(_translate("Araclar", "Araç Türü: "))
        self.labelParkYeri.setText(_translate("Araclar", "Park Yeri: "))
        self.txtAracSahibi.setPlaceholderText(_translate("Araclar", "Araç sahibinin adı ve soyadı"))
        self.txtPlaka.setPlaceholderText(_translate("Araclar", "Örn: 43 ABC 123"))
        self.btnGirisYap.setText(_translate("Araclar", "Araç Girişi Yap"))
        self.btnDuzenle.setText(_translate("Araclar", "Seçili Aracı Düzenle"))
        self.btnCikisYap.setText(_translate("Araclar", "Araç Çıkışı Yap"))
        self.txtAracAra.setPlaceholderText(_translate("Araclar", "İçerideki araçlarda plaka, araç sahibi veya park yerine göre ara..."))
        item = self.tableAraclar.horizontalHeaderItem(0)
        item.setText(_translate("Araclar", "Plaka"))
        item = self.tableAraclar.horizontalHeaderItem(1)
        item.setText(_translate("Araclar", "Araç Sahibi"))
        item = self.tableAraclar.horizontalHeaderItem(2)
        item.setText(_translate("Araclar", "Araç Türü"))
        item = self.tableAraclar.horizontalHeaderItem(3)
        item.setText(_translate("Araclar", "Park Yeri"))
        item = self.tableAraclar.horizontalHeaderItem(4)
        item.setText(_translate("Araclar", "Giriş Saati"))
        item = self.tableAraclar.horizontalHeaderItem(5)
        item.setText(_translate("Araclar", "Durum"))
from ui.tablo import SecimTemizleyenTablo
