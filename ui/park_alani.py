from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_ParkAlani(object):
    def setupUi(self, ParkAlani):
        ParkAlani.setObjectName("ParkAlani")
        ParkAlani.resize(1074, 700)
        ParkAlani.setStyleSheet("QPushButton#btnTumParklar {\n"
"    background-color: #334155;\n"
"    color: white;\n"
"    border: 2px solid transparent;\n"
"    border-radius: 6px;\n"
"    padding: 8px 16px;\n"
"    font: bold 10pt \"Segoe UI\";\n"
"}\n"
"\n"
"QPushButton#btnTumParklar:hover {\n"
"    background-color: #1E293B;\n"
"}\n"
"\n"
"QPushButton#btnTumParklar:checked {\n"
"    background-color: #0F172A;\n"
"    border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton#btnBosParklar {\n"
"    background-color: #22C55E;\n"
"    color: white;\n"
"    border: 2px solid transparent;\n"
"    border-radius: 6px;\n"
"    padding: 8px 16px;\n"
"    font: bold 10pt \"Segoe UI\";\n"
"}\n"
"\n"
"QPushButton#btnBosParklar:hover {\n"
"    background-color: #16A34A;\n"
"}\n"
"\n"
"QPushButton#btnBosParklar:checked {\n"
"    background-color: #15803D;\n"
"    border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton#btnDoluParklar {\n"
"    background-color: #ff0000;\n"
"    color: white;\n"
"    border: 2px solid transparent;\n"
"    border-radius: 6px;\n"
"    padding: 8px 16px;\n"
"    font: bold 10pt \"Segoe UI\";\n"
"}\n"
"\n"
"QPushButton#btnDoluParklar:hover {\n"
"    background-color: #810000;\n"
"}\n"
"\n"
"QPushButton#btnDoluParklar:checked {\n"
"    background-color: #610000;\n"
"    border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton#btnRezerveParklar {\n"
"    background-color: #EAB308;\n"
"    color: white;\n"
"    border: 2px solid transparent;\n"
"    border-radius: 6px;\n"
"    padding: 8px 16px;\n"
"    font: bold 10pt \"Segoe UI\";\n"
"}\n"
"\n"
"QPushButton#btnRezerveParklar:hover {\n"
"    background-color: #CA8A04;\n"
"}\n"
"\n"
"QPushButton#btnRezerveParklar:checked {\n"
"    background-color: #A16207;\n"
"    border: 3px solid white;\n"
"}")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(ParkAlani)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.verticalLayout.setSpacing(15)
        self.verticalLayout.setObjectName("verticalLayout")
        self.labelBaslik = QtWidgets.QLabel(ParkAlani)
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        font.setWeight(75)
        self.labelBaslik.setFont(font)
        self.labelBaslik.setObjectName("labelBaslik")
        self.verticalLayout.addWidget(self.labelBaslik)
        self.frameParkAlanlari = QtWidgets.QFrame(ParkAlani)
        self.frameParkAlanlari.setMinimumSize(QtCore.QSize(0, 400))
        self.frameParkAlanlari.setStyleSheet("QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 12px;\n"
"}")
        self.frameParkAlanlari.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frameParkAlanlari.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frameParkAlanlari.setObjectName("frameParkAlanlari")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.frameParkAlanlari)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.tabWidget = QtWidgets.QTabWidget(self.frameParkAlanlari)
        self.tabWidget.setStyleSheet("QTabBar::tab {\n"
"    background-color: #E2E8F0;\n"
"    color: #334155;\n"
"    padding: 8px 20px;\n"
"    min-width: 65px;;\n"
"    margin-right: 4px;\n"
"    border-top-left-radius: 6px;\n"
"    border-top-right-radius: 6px;\n"
"}\n"
"\n"
"QTabBar::tab:selected {\n"
"    background-color: #1E293B;\n"
"    color: white;\n"
"    font-weight: bold;\n"
"}")
        self.tabWidget.setObjectName("tabWidget")
        self.tabA = QtWidgets.QWidget()
        self.tabA.setObjectName("tabA")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.tabA)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.labelABlok = QtWidgets.QLabel(self.tabA)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelABlok.sizePolicy().hasHeightForWidth())
        self.labelABlok.setSizePolicy(sizePolicy)
        self.labelABlok.setMinimumSize(QtCore.QSize(0, 35))
        font = QtGui.QFont()
        font.setPointSize(13)
        font.setBold(True)
        font.setWeight(75)
        self.labelABlok.setFont(font)
        self.labelABlok.setAlignment(QtCore.Qt.AlignCenter)
        self.labelABlok.setObjectName("labelABlok")
        self.verticalLayout_4.addWidget(self.labelABlok)
        self.gridParkYerleriA = QtWidgets.QGridLayout()
        self.gridParkYerleriA.setContentsMargins(20, 20, 20, 20)
        self.gridParkYerleriA.setSpacing(15)
        self.gridParkYerleriA.setObjectName("gridParkYerleriA")
        self.verticalLayout_4.addLayout(self.gridParkYerleriA)
        self.tabWidget.addTab(self.tabA, "")
        self.tabB = QtWidgets.QWidget()
        self.tabB.setObjectName("tabB")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.tabB)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.labelBBlok = QtWidgets.QLabel(self.tabB)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelBBlok.sizePolicy().hasHeightForWidth())
        self.labelBBlok.setSizePolicy(sizePolicy)
        self.labelBBlok.setMinimumSize(QtCore.QSize(0, 35))
        font = QtGui.QFont()
        font.setPointSize(13)
        font.setBold(True)
        font.setWeight(75)
        self.labelBBlok.setFont(font)
        self.labelBBlok.setAlignment(QtCore.Qt.AlignCenter)
        self.labelBBlok.setObjectName("labelBBlok")
        self.verticalLayout_5.addWidget(self.labelBBlok)
        self.gridParkYerleriB = QtWidgets.QGridLayout()
        self.gridParkYerleriB.setContentsMargins(20, 20, 20, 20)
        self.gridParkYerleriB.setSpacing(15)
        self.gridParkYerleriB.setObjectName("gridParkYerleriB")
        self.verticalLayout_5.addLayout(self.gridParkYerleriB)
        self.tabWidget.addTab(self.tabB, "")
        self.verticalLayout_3.addWidget(self.tabWidget)
        self.verticalLayout.addWidget(self.frameParkAlanlari)
        self.labelParkDurumu = QtWidgets.QLabel(ParkAlani)
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.labelParkDurumu.setFont(font)
        self.labelParkDurumu.setStyleSheet("QLabel {\n"
"    color: #475569;\n"
"    background-color: #E2E8F0;\n"
"    border-radius: 8px;\n"
"    padding: 10px;\n"
"}")
        self.labelParkDurumu.setAlignment(QtCore.Qt.AlignCenter)
        self.labelParkDurumu.setObjectName("labelParkDurumu")
        self.verticalLayout.addWidget(self.labelParkDurumu)
        self.labelParkBilgisi = QtWidgets.QLabel(ParkAlani)
        font = QtGui.QFont()
        font.setPointSize(-1)
        font.setBold(True)
        font.setWeight(75)
        self.labelParkBilgisi.setFont(font)
        self.labelParkBilgisi.setStyleSheet("QLabel {\n"
"    color: #1E293B;\n"
"    background-color: white;\n"
"    border: 1px solid #E2E8F0;\n"
"    border-radius: 8px;\n"
"    padding: 12px;\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"}")
        self.labelParkBilgisi.setObjectName("labelParkBilgisi")
        self.verticalLayout.addWidget(self.labelParkBilgisi)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.btnTumParklar = QtWidgets.QPushButton(ParkAlani)
        self.btnTumParklar.setMinimumSize(QtCore.QSize(0, 50))
        self.btnTumParklar.setStyleSheet("")
        self.btnTumParklar.setObjectName("btnTumParklar")
        self.horizontalLayout.addWidget(self.btnTumParklar)
        self.btnBosParklar = QtWidgets.QPushButton(ParkAlani)
        self.btnBosParklar.setMinimumSize(QtCore.QSize(0, 50))
        self.btnBosParklar.setStyleSheet("\n"
"")
        self.btnBosParklar.setObjectName("btnBosParklar")
        self.horizontalLayout.addWidget(self.btnBosParklar)
        self.btnDoluParklar = QtWidgets.QPushButton(ParkAlani)
        self.btnDoluParklar.setMinimumSize(QtCore.QSize(0, 50))
        self.btnDoluParklar.setStyleSheet("")
        self.btnDoluParklar.setObjectName("btnDoluParklar")
        self.horizontalLayout.addWidget(self.btnDoluParklar)
        self.btnRezerveParklar = QtWidgets.QPushButton(ParkAlani)
        self.btnRezerveParklar.setMinimumSize(QtCore.QSize(0, 50))
        self.btnRezerveParklar.setObjectName("btnRezerveParklar")
        self.horizontalLayout.addWidget(self.btnRezerveParklar)
        self.verticalLayout.addLayout(self.horizontalLayout)
        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.retranslateUi(ParkAlani)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(ParkAlani)

    def retranslateUi(self, ParkAlani):
        _translate = QtCore.QCoreApplication.translate
        ParkAlani.setWindowTitle(_translate("ParkAlani", "Form"))
        self.labelBaslik.setText(_translate("ParkAlani", "Canlı Park Alanı"))
        self.labelABlok.setText(_translate("ParkAlani", "A BLOĞU"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tabA), _translate("ParkAlani", "A Blok"))
        self.labelBBlok.setText(_translate("ParkAlani", "B BLOĞU"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tabB), _translate("ParkAlani", "B Blok"))
        self.labelParkDurumu.setText(_translate("ParkAlani", "<span style=\"color:#22C55E;\">● Boş</span>\n"
"&nbsp;&nbsp;\n"
"<span style=\"color:#EF4444;\">● Dolu</span>\n"
"&nbsp;&nbsp;\n"
"<span style=\"color:#EAB308;\">● Rezerve</span>"))
        self.labelParkBilgisi.setText(_translate("ParkAlani", "Toplam Park Yeri: 60     Boş: 40     Dolu: 20"))
        self.btnTumParklar.setText(_translate("ParkAlani", "Tüm Park Yerleri"))
        self.btnBosParklar.setText(_translate("ParkAlani", "Boş Park Yerleri"))
        self.btnDoluParklar.setText(_translate("ParkAlani", "Dolu Park Yerleri"))
        self.btnRezerveParklar.setText(_translate("ParkAlani", "Rezerve Park Yerleri"))
