from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1158, 700)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setStyleSheet("QWidget#centralWidget {\n"
"    background-color: #F1F5F9;\n"
"}")
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.frameSolMenu = QtWidgets.QFrame(self.centralwidget)
        self.frameSolMenu.setMinimumSize(QtCore.QSize(280, 0))
        self.frameSolMenu.setMaximumSize(QtCore.QSize(280, 16777215))
        self.frameSolMenu.setStyleSheet("QFrame#frameSolMenu {\n"
"    background-color: #1E293B;\n"
"}\n"
"\n"
"QFrame#frameSolMenu QPushButton {\n"
"    background-color: #1E293B;\n"
"    color: white;\n"
"    border: 1px solid #334155;\n"
"    border-radius: 6px;\n"
"    padding: 12px;\n"
"    text-align: left;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QFrame#frameSolMenu QPushButton:hover {\n"
"    background-color: #334155;\n"
"    border: 1px solid #475569;\n"
"}\n"
"\n"
"QFrame#frameSolMenu QPushButton:checked {\n"
"    background-color: #334155;\n"
"    border-left: 4px solid #38BDF8;\n"
"}")
        self.frameSolMenu.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameSolMenu.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameSolMenu.setObjectName("frameSolMenu")
        self.verticalLayout_8 = QtWidgets.QVBoxLayout(self.frameSolMenu)
        self.verticalLayout_8.setContentsMargins(10, 20, 10, 15)
        self.verticalLayout_8.setSpacing(8)
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout()
        self.verticalLayout_2.setContentsMargins(10, 20, 10, 15)
        self.verticalLayout_2.setSpacing(12)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.labelLogo = QtWidgets.QLabel(self.frameSolMenu)
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.labelLogo.setFont(font)
        self.labelLogo.setStyleSheet("color: white;\n"
"font-size: 18px;\n"
"font-weight: bold;")
        self.labelLogo.setAlignment(QtCore.Qt.AlignCenter)
        self.labelLogo.setObjectName("labelLogo")
        self.verticalLayout_2.addWidget(self.labelLogo)
        self.btnAnaSayfa = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnAnaSayfa.setMinimumSize(QtCore.QSize(0, 42))
        self.btnAnaSayfa.setMaximumSize(QtCore.QSize(16777215, 42))
        self.btnAnaSayfa.setCheckable(True)
        self.btnAnaSayfa.setChecked(True)
        self.btnAnaSayfa.setObjectName("btnAnaSayfa")
        self.verticalLayout_2.addWidget(self.btnAnaSayfa)
        self.btnParkAlani = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnParkAlani.setMinimumSize(QtCore.QSize(0, 42))
        self.btnParkAlani.setMaximumSize(QtCore.QSize(16777215, 42))
        self.btnParkAlani.setCheckable(True)
        self.btnParkAlani.setObjectName("btnParkAlani")
        self.verticalLayout_2.addWidget(self.btnParkAlani)
        self.btnAboneler = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnAboneler.setMinimumSize(QtCore.QSize(0, 42))
        self.btnAboneler.setMaximumSize(QtCore.QSize(16777215, 42))
        self.btnAboneler.setCheckable(True)
        self.btnAboneler.setObjectName("btnAboneler")
        self.verticalLayout_2.addWidget(self.btnAboneler)
        self.btnAraclar = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnAraclar.setMinimumSize(QtCore.QSize(0, 42))
        self.btnAraclar.setMaximumSize(QtCore.QSize(16777215, 42))
        self.btnAraclar.setStyleSheet("")
        self.btnAraclar.setCheckable(True)
        self.btnAraclar.setObjectName("btnAraclar")
        self.verticalLayout_2.addWidget(self.btnAraclar)
        self.btnRaporlar = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnRaporlar.setMinimumSize(QtCore.QSize(0, 42))
        self.btnRaporlar.setMaximumSize(QtCore.QSize(16777215, 42))
        self.btnRaporlar.setCheckable(True)
        self.btnRaporlar.setObjectName("btnRaporlar")
        self.verticalLayout_2.addWidget(self.btnRaporlar)
        self.btnGecmis = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnGecmis.setCheckable(True)
        self.btnGecmis.setObjectName("btnGecmis")
        self.verticalLayout_2.addWidget(self.btnGecmis)
        self.btnAyarlar = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnAyarlar.setMinimumSize(QtCore.QSize(0, 42))
        self.btnAyarlar.setMaximumSize(QtCore.QSize(16777215, 42))
        self.btnAyarlar.setCheckable(True)
        self.btnAyarlar.setObjectName("btnAyarlar")
        self.verticalLayout_2.addWidget(self.btnAyarlar)
        spacerItem = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_2.addItem(spacerItem)
        self.btnCikis = QtWidgets.QPushButton(self.frameSolMenu)
        self.btnCikis.setMinimumSize(QtCore.QSize(0, 42))
        self.btnCikis.setMaximumSize(QtCore.QSize(16777215, 42))
        self.btnCikis.setObjectName("btnCikis")
        self.verticalLayout_2.addWidget(self.btnCikis)
        self.verticalLayout_8.addLayout(self.verticalLayout_2)
        self.horizontalLayout.addWidget(self.frameSolMenu)
        self.widgetIcerik = QtWidgets.QWidget(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widgetIcerik.sizePolicy().hasHeightForWidth())
        self.widgetIcerik.setSizePolicy(sizePolicy)
        self.widgetIcerik.setStyleSheet("")
        self.widgetIcerik.setObjectName("widgetIcerik")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.widgetIcerik)
        self.verticalLayout.setContentsMargins(15, 15, 15, 15)
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setObjectName("verticalLayout")
        self.stackedWidgetSayfalar = QtWidgets.QStackedWidget(self.widgetIcerik)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.stackedWidgetSayfalar.sizePolicy().hasHeightForWidth())
        self.stackedWidgetSayfalar.setSizePolicy(sizePolicy)
        self.stackedWidgetSayfalar.setObjectName("stackedWidgetSayfalar")
        self.sayfaAnaSayfa = QtWidgets.QWidget()
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.sayfaAnaSayfa.sizePolicy().hasHeightForWidth())
        self.sayfaAnaSayfa.setSizePolicy(sizePolicy)
        self.sayfaAnaSayfa.setObjectName("sayfaAnaSayfa")
        self.verticalLayout_10 = QtWidgets.QVBoxLayout(self.sayfaAnaSayfa)
        self.verticalLayout_10.setObjectName("verticalLayout_10")
        self.frameUstBaslik = QtWidgets.QFrame(self.sayfaAnaSayfa)
        self.frameUstBaslik.setStyleSheet("QFrame#frameUstBaslik {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.frameUstBaslik.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameUstBaslik.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameUstBaslik.setObjectName("frameUstBaslik")
        self.verticalLayout_7 = QtWidgets.QVBoxLayout(self.frameUstBaslik)
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setSpacing(10)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.labelBaslik = QtWidgets.QLabel(self.frameUstBaslik)
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        font.setUnderline(False)
        font.setWeight(75)
        font.setStrikeOut(False)
        self.labelBaslik.setFont(font)
        self.labelBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.labelBaslik.setObjectName("labelBaslik")
        self.horizontalLayout_5.addWidget(self.labelBaslik)
        self.labelTarih = QtWidgets.QLabel(self.frameUstBaslik)
        font = QtGui.QFont()
        font.setPointSize(10)
        self.labelTarih.setFont(font)
        self.labelTarih.setStyleSheet("color: #64748B;")
        self.labelTarih.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignTrailing|QtCore.Qt.AlignVCenter)
        self.labelTarih.setObjectName("labelTarih")
        self.horizontalLayout_5.addWidget(self.labelTarih)
        self.horizontalLayout_5.setStretch(0, 10)
        self.horizontalLayout_5.setStretch(1, 1)
        self.verticalLayout_7.addLayout(self.horizontalLayout_5)
        self.verticalLayout_10.addWidget(self.frameUstBaslik)
        self.frameIstatistikler = QtWidgets.QFrame(self.sayfaAnaSayfa)
        self.frameIstatistikler.setMinimumSize(QtCore.QSize(0, 130))
        self.frameIstatistikler.setStyleSheet("QFrame#frameIstatistikler QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 10px;\n"
"}\n"
"QFrame#frameIstatistikler QLabel {\n"
"    color: #334155;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QFrame#frameIstatistikler QLabel#labelToplamDeger,\n"
"QFrame#frameIstatistikler QLabel#labelBosDeger,\n"
"QFrame#frameIstatistikler QLabel#labelDoluDeger,\n"
"QFrame#frameIstatistikler QLabel#labelRezerveDeger,\n"
"QFrame#frameIstatistikler QLabel#labelDolulukDeger {\n"
"    font-size: 24px;\n"
"    font-weight: bold;\n"
"    color: #1E293B;\n"
"}\n"
"QFrame#frameIstatistikler {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.frameIstatistikler.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameIstatistikler.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameIstatistikler.setObjectName("frameIstatistikler")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout(self.frameIstatistikler)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.frameToplamPark = QtWidgets.QFrame(self.frameIstatistikler)
        self.frameToplamPark.setMinimumSize(QtCore.QSize(150, 100))
        self.frameToplamPark.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameToplamPark.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameToplamPark.setObjectName("frameToplamPark")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.frameToplamPark)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.labelToplamBaslik = QtWidgets.QLabel(self.frameToplamPark)
        self.labelToplamBaslik.setMinimumSize(QtCore.QSize(120, 0))
        self.labelToplamBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.labelToplamBaslik.setWordWrap(True)
        self.labelToplamBaslik.setObjectName("labelToplamBaslik")
        self.verticalLayout_3.addWidget(self.labelToplamBaslik)
        self.labelToplamDeger = QtWidgets.QLabel(self.frameToplamPark)
        self.labelToplamDeger.setAlignment(QtCore.Qt.AlignCenter)
        self.labelToplamDeger.setObjectName("labelToplamDeger")
        self.verticalLayout_3.addWidget(self.labelToplamDeger)
        self.horizontalLayout_2.addWidget(self.frameToplamPark)
        self.frameBosPark = QtWidgets.QFrame(self.frameIstatistikler)
        self.frameBosPark.setMinimumSize(QtCore.QSize(150, 100))
        self.frameBosPark.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameBosPark.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameBosPark.setObjectName("frameBosPark")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.frameBosPark)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.labelBosBaslik = QtWidgets.QLabel(self.frameBosPark)
        self.labelBosBaslik.setMinimumSize(QtCore.QSize(120, 0))
        self.labelBosBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.labelBosBaslik.setWordWrap(True)
        self.labelBosBaslik.setObjectName("labelBosBaslik")
        self.verticalLayout_4.addWidget(self.labelBosBaslik)
        self.labelBosDeger = QtWidgets.QLabel(self.frameBosPark)
        self.labelBosDeger.setAlignment(QtCore.Qt.AlignCenter)
        self.labelBosDeger.setObjectName("labelBosDeger")
        self.verticalLayout_4.addWidget(self.labelBosDeger)
        self.horizontalLayout_2.addWidget(self.frameBosPark)
        self.frameDoluPark = QtWidgets.QFrame(self.frameIstatistikler)
        self.frameDoluPark.setMinimumSize(QtCore.QSize(150, 100))
        self.frameDoluPark.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameDoluPark.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameDoluPark.setObjectName("frameDoluPark")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.frameDoluPark)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.labelDoluBaslik = QtWidgets.QLabel(self.frameDoluPark)
        self.labelDoluBaslik.setMinimumSize(QtCore.QSize(120, 0))
        self.labelDoluBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.labelDoluBaslik.setWordWrap(True)
        self.labelDoluBaslik.setObjectName("labelDoluBaslik")
        self.verticalLayout_5.addWidget(self.labelDoluBaslik)
        self.labelDoluDeger = QtWidgets.QLabel(self.frameDoluPark)
        self.labelDoluDeger.setAlignment(QtCore.Qt.AlignCenter)
        self.labelDoluDeger.setObjectName("labelDoluDeger")
        self.verticalLayout_5.addWidget(self.labelDoluDeger)
        self.horizontalLayout_2.addWidget(self.frameDoluPark)
        self.frameRezervePark = QtWidgets.QFrame(self.frameIstatistikler)
        self.frameRezervePark.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameRezervePark.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameRezervePark.setObjectName("frameRezervePark")
        self.verticalLayout_9 = QtWidgets.QVBoxLayout(self.frameRezervePark)
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.labelRezerveBaslik = QtWidgets.QLabel(self.frameRezervePark)
        self.labelRezerveBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.labelRezerveBaslik.setObjectName("labelRezerveBaslik")
        self.verticalLayout_9.addWidget(self.labelRezerveBaslik)
        self.labelRezerveDeger = QtWidgets.QLabel(self.frameRezervePark)
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.labelRezerveDeger.setFont(font)
        self.labelRezerveDeger.setAlignment(QtCore.Qt.AlignCenter)
        self.labelRezerveDeger.setObjectName("labelRezerveDeger")
        self.verticalLayout_9.addWidget(self.labelRezerveDeger)
        self.horizontalLayout_2.addWidget(self.frameRezervePark)
        self.frameDolulukOrani = QtWidgets.QFrame(self.frameIstatistikler)
        self.frameDolulukOrani.setMinimumSize(QtCore.QSize(150, 100))
        self.frameDolulukOrani.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameDolulukOrani.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameDolulukOrani.setObjectName("frameDolulukOrani")
        self.verticalLayout_6 = QtWidgets.QVBoxLayout(self.frameDolulukOrani)
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.labelDolulukBaslik = QtWidgets.QLabel(self.frameDolulukOrani)
        self.labelDolulukBaslik.setMinimumSize(QtCore.QSize(120, 0))
        self.labelDolulukBaslik.setAlignment(QtCore.Qt.AlignCenter)
        self.labelDolulukBaslik.setWordWrap(True)
        self.labelDolulukBaslik.setObjectName("labelDolulukBaslik")
        self.verticalLayout_6.addWidget(self.labelDolulukBaslik)
        self.labelDolulukDeger = QtWidgets.QLabel(self.frameDolulukOrani)
        self.labelDolulukDeger.setAlignment(QtCore.Qt.AlignCenter)
        self.labelDolulukDeger.setObjectName("labelDolulukDeger")
        self.verticalLayout_6.addWidget(self.labelDolulukDeger)
        self.horizontalLayout_2.addWidget(self.frameDolulukOrani)
        self.horizontalLayout_3.addLayout(self.horizontalLayout_2)
        self.verticalLayout_10.addWidget(self.frameIstatistikler)
        self.btnAbonelikUyari = QtWidgets.QPushButton(self.sayfaAnaSayfa)
        self.btnAbonelikUyari.setStyleSheet("QPushButton {\n"
"    background-color: #B45309;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    padding: 10px 15px;\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"    text-align: left;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #92400E;\n"
"}")
        self.btnAbonelikUyari.setObjectName("btnAbonelikUyari")
        self.verticalLayout_10.addWidget(self.btnAbonelikUyari)
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setContentsMargins(15, -1, -1, -1)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.labelSonIslemler = QtWidgets.QLabel(self.sayfaAnaSayfa)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelSonIslemler.sizePolicy().hasHeightForWidth())
        self.labelSonIslemler.setSizePolicy(sizePolicy)
        self.labelSonIslemler.setSizeIncrement(QtCore.QSize(0, 0))
        self.labelSonIslemler.setBaseSize(QtCore.QSize(0, 0))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setUnderline(False)
        font.setWeight(75)
        self.labelSonIslemler.setFont(font)
        self.labelSonIslemler.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.labelSonIslemler.setMidLineWidth(6)
        self.labelSonIslemler.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.labelSonIslemler.setObjectName("labelSonIslemler")
        self.horizontalLayout_4.addWidget(self.labelSonIslemler)
        self.verticalLayout_10.addLayout(self.horizontalLayout_4)
        self.tableSonIslemler = QtWidgets.QTableWidget(self.sayfaAnaSayfa)
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        self.tableSonIslemler.setFont(font)
        self.tableSonIslemler.setStyleSheet("QTableWidget#tableSonIslemler {\n"
"    background-color: white;\n"
"    alternate-background-color: #F0F9FF;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 6px;\n"
"    gridline-color: #E2E8F0;\n"
"    selection-background-color: #BAE6FD;\n"
"    selection-color: #0C4A6E;\n"
"}\n"
"\n"
"QTableWidget#tableSonIslemler QHeaderView::section {\n"
"    background-color: #0F766E;\n"
"    color: white;\n"
"    padding: 10px;\n"
"    border: none;\n"
"    border-right: 1px solid #115E59;\n"
"    font-weight: bold;\n"
"}")
        self.tableSonIslemler.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tableSonIslemler.setAlternatingRowColors(True)
        self.tableSonIslemler.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tableSonIslemler.setColumnCount(5)
        self.tableSonIslemler.setObjectName("tableSonIslemler")
        self.tableSonIslemler.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        self.tableSonIslemler.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableSonIslemler.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableSonIslemler.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableSonIslemler.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableSonIslemler.setHorizontalHeaderItem(4, item)
        self.tableSonIslemler.horizontalHeader().setCascadingSectionResizes(False)
        self.tableSonIslemler.horizontalHeader().setDefaultSectionSize(100)
        self.tableSonIslemler.horizontalHeader().setSortIndicatorShown(False)
        self.tableSonIslemler.horizontalHeader().setStretchLastSection(False)
        self.tableSonIslemler.verticalHeader().setCascadingSectionResizes(False)
        self.tableSonIslemler.verticalHeader().setDefaultSectionSize(30)
        self.tableSonIslemler.verticalHeader().setMinimumSectionSize(23)
        self.tableSonIslemler.verticalHeader().setStretchLastSection(False)
        self.verticalLayout_10.addWidget(self.tableSonIslemler)
        self.stackedWidgetSayfalar.addWidget(self.sayfaAnaSayfa)
        self.sayfaParkAlani = QtWidgets.QWidget()
        self.sayfaParkAlani.setObjectName("sayfaParkAlani")
        self.stackedWidgetSayfalar.addWidget(self.sayfaParkAlani)
        self.verticalLayout.addWidget(self.stackedWidgetSayfalar)
        self.horizontalLayout.addWidget(self.widgetIcerik)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.stackedWidgetSayfalar.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.labelLogo.setText(_translate("MainWindow", "AKILLI OTOPARK"))
        self.btnAnaSayfa.setText(_translate("MainWindow", "Ana Sayfa"))
        self.btnParkAlani.setText(_translate("MainWindow", "Canlı Park Alanı"))
        self.btnAboneler.setText(_translate("MainWindow", "Abone Yönetimi"))
        self.btnAraclar.setText(_translate("MainWindow", "Araç Giriş / Çıkış"))
        self.btnRaporlar.setText(_translate("MainWindow", "Raporlama"))
        self.btnGecmis.setText(_translate("MainWindow", "Araç Geçmişi"))
        self.btnAyarlar.setText(_translate("MainWindow", "Ayarlar"))
        self.btnCikis.setText(_translate("MainWindow", "Programı Kapat"))
        self.labelBaslik.setText(_translate("MainWindow", "Otopark Yönetim Paneli"))
        self.labelTarih.setText(_translate("MainWindow", "24 Kasım 2026"))
        self.labelToplamBaslik.setText(_translate("MainWindow", "Toplam Park Yeri"))
        self.labelToplamDeger.setText(_translate("MainWindow", "60"))
        self.labelBosBaslik.setText(_translate("MainWindow", "Boş Park Yeri"))
        self.labelBosDeger.setText(_translate("MainWindow", "45"))
        self.labelDoluBaslik.setText(_translate("MainWindow", "Dolu Park Yeri"))
        self.labelDoluDeger.setText(_translate("MainWindow", "12"))
        self.labelRezerveBaslik.setText(_translate("MainWindow", "Rezerve Park Yeri"))
        self.labelRezerveDeger.setText(_translate("MainWindow", "3"))
        self.labelDolulukBaslik.setText(_translate("MainWindow", "Doluluk Oranı"))
        self.labelDolulukDeger.setText(_translate("MainWindow", "%33"))
        self.btnAbonelikUyari.setText(_translate("MainWindow", "Bitmek üzere olan abonelikler"))
        self.labelSonIslemler.setText(_translate("MainWindow", "Son Araç İşlemleri"))
        item = self.tableSonIslemler.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "Plaka"))
        item = self.tableSonIslemler.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "İşlem Türü"))
        item = self.tableSonIslemler.horizontalHeaderItem(2)
        item.setText(_translate("MainWindow", "Giriş Saati"))
        item = self.tableSonIslemler.horizontalHeaderItem(3)
        item.setText(_translate("MainWindow", "Çıkış Saati"))
        item = self.tableSonIslemler.horizontalHeaderItem(4)
        item.setText(_translate("MainWindow", "Ücret"))
