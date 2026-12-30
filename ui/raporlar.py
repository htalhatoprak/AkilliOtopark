from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Raporlar(object):
    def setupUi(self, Raporlar):
        Raporlar.setObjectName("Raporlar")
        Raporlar.resize(1083, 877)
        Raporlar.setStyleSheet("QWidget {\n"
"    background-color: #F1F5F9;\n"
"    color: #1E293B;\n"
"    font-family: \"Segoe UI\";\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"QLabel#labelBaslik {\n"
"    background-color: transparent;\n"
"    color: #1E293B;\n"
"    font-size: 22pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}\n"
"QLabel#labelAciklama {\n"
"    background-color: transparent;\n"
"    color: #64748B;\n"
"    font-size: 10pt;\n"
"    font-weight: normal;\n"
"    border: none;\n"
"}\n"
"\n"
"\n"
"QFrame {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QLabel#labelToplamArac,\n"
"QLabel#labelToplamGelir,\n"
"QLabel#labelOrtalamaSure,\n"
"QLabel#labelDolulukOrani {\n"
"    background-color: transparent;\n"
"    color: #64748B;\n"
"    font-size: 10pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}\n"
"\n"
"QLabel#labelToplamAracDeger,\n"
"QLabel#labelToplamGelirDeger,\n"
"QLabel#labelOrtalamaSureDeger,\n"
"QLabel#labelDolulukOraniDeger {\n"
"    background-color: transparent;\n"
"    color: #1E293B;\n"
"    font-size: 22pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}\n"
"\n"
"QFrame#frameGrafik {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QWidget#widgetGrafik,\n"
"QWidget#widgetAracTurGrafik {\n"
"    background-color: #F8FAFC;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QLabel#labelAracBaslik {\n"
"    color: #1E293B;\n"
"    font: bold 11pt \"Segoe UI\";\n"
"    padding: 5px;\n"
"}\n"
"QDateEdit {\n"
"    background-color: #FFFFFF;\n"
"    color: #1E293B;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 5px;\n"
"    padding: 7px;\n"
"}\n"
"\n"
"QDateEdit:focus {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QComboBox#comboGrafik {\n"
"    background-color: white;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 6px;\n"
"    padding: 5px 10px;\n"
"    color: #1E293B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#btnRaporGetir, QPushButton#btnDisaAktar {\n"
"    background-color: #2563EB;\n"
"    color: #FFFFFF;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 9px 20px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#btnRaporGetir:hover, QPushButton#btnDisaAktar:hover {\n"
"    background-color: #1D4ED8;\n"
"}\n"
"\n"
"QPushButton#btnRaporGetir:pressed, QPushButton#btnDisaAktar:pressed {\n"
"    background-color: #1E40AF;\n"
"}\n"
"QLabel#labelBaslangicTarihi,\n"
"QLabel#labelBitisTarihi {\n"
"    background-color: transparent;\n"
"    color: #475569;\n"
"    font-size: 10pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}\n"
"\n"
"QDateEdit#dateBaslangic,\n"
"QDateEdit#dateBitis {\n"
"    background-color: #FFFFFF;\n"
"    color: #1E293B;\n"
"    border: 1px solid #CBD5E1;\n"
"    border-radius: 6px;\n"
"    padding: 8px 10px;\n"
"    min-height: 24px;\n"
"}\n"
"\n"
"QDateEdit#dateBaslangic:hover,\n"
"QDateEdit#dateBitis:hover {\n"
"    border: 1px solid #94A3B8;\n"
"}\n"
"\n"
"QDateEdit#dateBaslangic:focus,\n"
"QDateEdit#dateBitis:focus {\n"
"    border: 1px solid #2563EB;\n"
"}\n"
"\n"
"QDateEdit::drop-down {\n"
"    subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 28px;\n"
"    border: none;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QPushButton#btnRaporGetir, QPushButton#btnDisaAktar {\n"
"    background-color: #2563EB;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 9px 22px;\n"
"    font-size: 10pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton#btnRaporGetir:hover, QPushButton#btnDisaAktar:hover {\n"
"    background-color: #1D4ED8;\n"
"}\n"
"\n"
"QPushButton#btnRaporGetir:pressed, QPushButton#btnDisaAktar:pressed {\n"
"    background-color: #1E40AF;\n"
"}\n"
"QFrame#frameAracCizgi {\n"
"    background-color: #2563EB;\n"
"    border: none;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QFrame#frameGelirCizgi {\n"
"    background-color: #16A34A;\n"
"    border: none;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QFrame#frameSureCizgi {\n"
"    background-color: #D97706;\n"
"    border: none;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QFrame#frameDolulukCizgi {\n"
"    background-color: #7C3AED;\n"
"    border: none;\n"
"    border-radius: 2px;\n"
"}\n"
"")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(Raporlar)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.verticalLayout_8 = QtWidgets.QVBoxLayout()
        self.verticalLayout_8.setContentsMargins(5, -1, -1, -1)
        self.verticalLayout_8.setSpacing(3)
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.labelBaslik = QtWidgets.QLabel(Raporlar)
        self.labelBaslik.setAlignment(QtCore.Qt.AlignBottom|QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft)
        self.labelBaslik.setObjectName("labelBaslik")
        self.verticalLayout_8.addWidget(self.labelBaslik)
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setContentsMargins(7, -1, -1, -1)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.labelAciklama = QtWidgets.QLabel(Raporlar)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelAciklama.sizePolicy().hasHeightForWidth())
        self.labelAciklama.setSizePolicy(sizePolicy)
        self.labelAciklama.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.labelAciklama.setObjectName("labelAciklama")
        self.horizontalLayout_3.addWidget(self.labelAciklama)
        self.verticalLayout_8.addLayout(self.horizontalLayout_3)
        self.verticalLayout_5.addLayout(self.verticalLayout_8)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.frameArac = QtWidgets.QFrame(Raporlar)
        self.frameArac.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameArac.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameArac.setObjectName("frameArac")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.frameArac)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.labelToplamArac = QtWidgets.QLabel(self.frameArac)
        self.labelToplamArac.setObjectName("labelToplamArac")
        self.verticalLayout_4.addWidget(self.labelToplamArac)
        self.labelToplamAracDeger = QtWidgets.QLabel(self.frameArac)
        self.labelToplamAracDeger.setObjectName("labelToplamAracDeger")
        self.verticalLayout_4.addWidget(self.labelToplamAracDeger)
        self.frameAracCizgi = QtWidgets.QFrame(self.frameArac)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frameAracCizgi.sizePolicy().hasHeightForWidth())
        self.frameAracCizgi.setSizePolicy(sizePolicy)
        self.frameAracCizgi.setMinimumSize(QtCore.QSize(0, 4))
        self.frameAracCizgi.setMaximumSize(QtCore.QSize(16777215, 4))
        self.frameAracCizgi.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameAracCizgi.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameAracCizgi.setObjectName("frameAracCizgi")
        self.verticalLayout_4.addWidget(self.frameAracCizgi)
        self.horizontalLayout.addWidget(self.frameArac)
        self.frameGelir = QtWidgets.QFrame(Raporlar)
        self.frameGelir.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameGelir.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameGelir.setObjectName("frameGelir")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.frameGelir)
        self.verticalLayout.setObjectName("verticalLayout")
        self.labelToplamGelir = QtWidgets.QLabel(self.frameGelir)
        self.labelToplamGelir.setObjectName("labelToplamGelir")
        self.verticalLayout.addWidget(self.labelToplamGelir)
        self.labelToplamGelirDeger = QtWidgets.QLabel(self.frameGelir)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelToplamGelirDeger.sizePolicy().hasHeightForWidth())
        self.labelToplamGelirDeger.setSizePolicy(sizePolicy)
        self.labelToplamGelirDeger.setObjectName("labelToplamGelirDeger")
        self.verticalLayout.addWidget(self.labelToplamGelirDeger)
        self.frameGelirCizgi = QtWidgets.QFrame(self.frameGelir)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frameGelirCizgi.sizePolicy().hasHeightForWidth())
        self.frameGelirCizgi.setSizePolicy(sizePolicy)
        self.frameGelirCizgi.setMinimumSize(QtCore.QSize(0, 4))
        self.frameGelirCizgi.setMaximumSize(QtCore.QSize(16777215, 4))
        self.frameGelirCizgi.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameGelirCizgi.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameGelirCizgi.setObjectName("frameGelirCizgi")
        self.verticalLayout.addWidget(self.frameGelirCizgi)
        self.horizontalLayout.addWidget(self.frameGelir)
        self.frameSure = QtWidgets.QFrame(Raporlar)
        self.frameSure.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameSure.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameSure.setObjectName("frameSure")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frameSure)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.labelOrtalamaSure = QtWidgets.QLabel(self.frameSure)
        self.labelOrtalamaSure.setObjectName("labelOrtalamaSure")
        self.verticalLayout_2.addWidget(self.labelOrtalamaSure)
        self.labelOrtalamaSureDeger = QtWidgets.QLabel(self.frameSure)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelOrtalamaSureDeger.sizePolicy().hasHeightForWidth())
        self.labelOrtalamaSureDeger.setSizePolicy(sizePolicy)
        self.labelOrtalamaSureDeger.setObjectName("labelOrtalamaSureDeger")
        self.verticalLayout_2.addWidget(self.labelOrtalamaSureDeger)
        self.frameSureCizgi = QtWidgets.QFrame(self.frameSure)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frameSureCizgi.sizePolicy().hasHeightForWidth())
        self.frameSureCizgi.setSizePolicy(sizePolicy)
        self.frameSureCizgi.setMinimumSize(QtCore.QSize(0, 4))
        self.frameSureCizgi.setMaximumSize(QtCore.QSize(16777215, 4))
        self.frameSureCizgi.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameSureCizgi.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameSureCizgi.setObjectName("frameSureCizgi")
        self.verticalLayout_2.addWidget(self.frameSureCizgi)
        self.horizontalLayout.addWidget(self.frameSure)
        self.frameDoluluk = QtWidgets.QFrame(Raporlar)
        self.frameDoluluk.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameDoluluk.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameDoluluk.setObjectName("frameDoluluk")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.frameDoluluk)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.labelDolulukOrani = QtWidgets.QLabel(self.frameDoluluk)
        self.labelDolulukOrani.setObjectName("labelDolulukOrani")
        self.verticalLayout_3.addWidget(self.labelDolulukOrani)
        self.labelDolulukOraniDeger = QtWidgets.QLabel(self.frameDoluluk)
        self.labelDolulukOraniDeger.setObjectName("labelDolulukOraniDeger")
        self.verticalLayout_3.addWidget(self.labelDolulukOraniDeger)
        self.frameDolulukCizgi = QtWidgets.QFrame(self.frameDoluluk)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frameDolulukCizgi.sizePolicy().hasHeightForWidth())
        self.frameDolulukCizgi.setSizePolicy(sizePolicy)
        self.frameDolulukCizgi.setMinimumSize(QtCore.QSize(0, 4))
        self.frameDolulukCizgi.setMaximumSize(QtCore.QSize(16777215, 4))
        self.frameDolulukCizgi.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameDolulukCizgi.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameDolulukCizgi.setObjectName("frameDolulukCizgi")
        self.verticalLayout_3.addWidget(self.frameDolulukCizgi)
        self.horizontalLayout.addWidget(self.frameDoluluk)
        self.verticalLayout_5.addLayout(self.horizontalLayout)
        self.frameGrafik = QtWidgets.QFrame(Raporlar)
        self.frameGrafik.setMinimumSize(QtCore.QSize(0, 300))
        self.frameGrafik.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameGrafik.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameGrafik.setObjectName("frameGrafik")
        self.verticalLayout_7 = QtWidgets.QVBoxLayout(self.frameGrafik)
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.verticalLayout_6 = QtWidgets.QVBoxLayout()
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.comboGrafik = QtWidgets.QComboBox(self.frameGrafik)
        self.comboGrafik.setObjectName("comboGrafik")
        self.comboGrafik.addItem("")
        self.comboGrafik.addItem("")
        self.verticalLayout_6.addWidget(self.comboGrafik)
        self.widgetGrafik = QtWidgets.QWidget(self.frameGrafik)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widgetGrafik.sizePolicy().hasHeightForWidth())
        self.widgetGrafik.setSizePolicy(sizePolicy)
        self.widgetGrafik.setMinimumSize(QtCore.QSize(0, 250))
        self.widgetGrafik.setObjectName("widgetGrafik")
        self.verticalLayout_6.addWidget(self.widgetGrafik)
        self.horizontalLayout_4.addLayout(self.verticalLayout_6)
        self.verticalLayout_9 = QtWidgets.QVBoxLayout()
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.labelAracBaslik = QtWidgets.QLabel(self.frameGrafik)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelAracBaslik.sizePolicy().hasHeightForWidth())
        self.labelAracBaslik.setSizePolicy(sizePolicy)
        self.labelAracBaslik.setObjectName("labelAracBaslik")
        self.verticalLayout_9.addWidget(self.labelAracBaslik)
        self.widgetAracTurGrafik = QtWidgets.QWidget(self.frameGrafik)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widgetAracTurGrafik.sizePolicy().hasHeightForWidth())
        self.widgetAracTurGrafik.setSizePolicy(sizePolicy)
        self.widgetAracTurGrafik.setObjectName("widgetAracTurGrafik")
        self.verticalLayout_9.addWidget(self.widgetAracTurGrafik)
        self.horizontalLayout_4.addLayout(self.verticalLayout_9)
        self.verticalLayout_7.addLayout(self.horizontalLayout_4)
        self.verticalLayout_5.addWidget(self.frameGrafik)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.labelBaslangicTarihi = QtWidgets.QLabel(Raporlar)
        self.labelBaslangicTarihi.setObjectName("labelBaslangicTarihi")
        self.horizontalLayout_2.addWidget(self.labelBaslangicTarihi)
        self.dateBaslangic = QtWidgets.QDateEdit(Raporlar)
        self.dateBaslangic.setCalendarPopup(True)
        self.dateBaslangic.setObjectName("dateBaslangic")
        self.horizontalLayout_2.addWidget(self.dateBaslangic)
        self.labelBitisTarihi = QtWidgets.QLabel(Raporlar)
        self.labelBitisTarihi.setObjectName("labelBitisTarihi")
        self.horizontalLayout_2.addWidget(self.labelBitisTarihi)
        self.dateBitis = QtWidgets.QDateEdit(Raporlar)
        self.dateBitis.setCalendarPopup(True)
        self.dateBitis.setObjectName("dateBitis")
        self.horizontalLayout_2.addWidget(self.dateBitis)
        self.btnRaporGetir = QtWidgets.QPushButton(Raporlar)
        self.btnRaporGetir.setObjectName("btnRaporGetir")
        self.horizontalLayout_2.addWidget(self.btnRaporGetir)
        self.btnDisaAktar = QtWidgets.QPushButton(Raporlar)
        self.btnDisaAktar.setObjectName("btnDisaAktar")
        self.horizontalLayout_2.addWidget(self.btnDisaAktar)
        self.verticalLayout_5.addLayout(self.horizontalLayout_2)

        self.retranslateUi(Raporlar)
        QtCore.QMetaObject.connectSlotsByName(Raporlar)

    def retranslateUi(self, Raporlar):
        _translate = QtCore.QCoreApplication.translate
        Raporlar.setWindowTitle(_translate("Raporlar", "Form"))
        self.labelBaslik.setText(_translate("Raporlar", "Otopark Raporları"))
        self.labelAciklama.setText(_translate("Raporlar", "Otopark performansı ve gelir analizleri"))
        self.labelToplamArac.setText(_translate("Raporlar", "Toplam Araç"))
        self.labelToplamAracDeger.setText(_translate("Raporlar", "0 araç"))
        self.labelToplamGelir.setText(_translate("Raporlar", "Toplam Gelir"))
        self.labelToplamGelirDeger.setText(_translate("Raporlar", "0 TL"))
        self.labelOrtalamaSure.setText(_translate("Raporlar", "Ortalama Park Süresi"))
        self.labelOrtalamaSureDeger.setText(_translate("Raporlar", "0 saat"))
        self.labelDolulukOrani.setText(_translate("Raporlar", "Ortalama Doluluk Oranı"))
        self.labelDolulukOraniDeger.setText(_translate("Raporlar", "%0"))
        self.comboGrafik.setItemText(0, _translate("Raporlar", "Günlük Gelir Analizi"))
        self.comboGrafik.setItemText(1, _translate("Raporlar", "Saatlik Giriş Yoğunluğu"))
        self.labelAracBaslik.setText(_translate("Raporlar", "Araç Türü Dağılımı"))
        self.labelBaslangicTarihi.setText(_translate("Raporlar", "Başlangıç Tarihi"))
        self.dateBaslangic.setDisplayFormat(_translate("Raporlar", "dd.MM.yyyy"))
        self.labelBitisTarihi.setText(_translate("Raporlar", "Bitiş Tarihi"))
        self.dateBitis.setDisplayFormat(_translate("Raporlar", "dd.MM.yyyy"))
        self.btnRaporGetir.setText(_translate("Raporlar", "Rapor Getir"))
        self.btnDisaAktar.setText(_translate("Raporlar", "Excel / PDF Aktar"))
