# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'design.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox,
    QGroupBox, QHBoxLayout, QLabel, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QSpacerItem,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(864, 650)
        MainWindow.setStyleSheet(u"\n"
"\n"
"QMainWindow, QWidget#centralwidget {\n"
"    background-color: #0B1220;\n"
"    color: #E5EDF7;\n"
"    font-family: \"Segoe UI\", Arial;\n"
"    font-size: 13px;\n"
"}\n"
"QWidget {\n"
"    color: #E5EDF7;\n"
"}\n"
"QGroupBox {\n"
"    background-color: #151F32;\n"
"    border: 1px solid #293A55;\n"
"    border-radius: 12px;\n"
"    margin-top: 17px;\n"
"    padding: 14px 12px 12px 12px;\n"
"    font-weight: 600;\n"
"    color: #70C8FF;\n"
"}\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    left: 14px;\n"
"    padding: 0 7px;\n"
"    background-color: #0B1220;\n"
"}\n"
"QLabel {\n"
"    background: transparent;\n"
"    color: #D8E3F0;\n"
"}\n"
"QLabel#voltageValue {\n"
"    color: #67D5FF;\n"
"    font-size: 32px;\n"
"    font-weight: 700;\n"
"    padding: 3px 0;\n"
"}\n"
"QLabel#powerStatusLabel {\n"
"    color: #FBBF24;\n"
"    font-size: 15px;\n"
"    font-weight: 700;\n"
"    background-color: #332A16;\n"
"    border: 1px solid #806323;\n"
""
                        "    border-radius: 7px;\n"
"    padding: 5px 10px;\n"
"}\n"
"QLabel#minVoltageValue, QLabel#maxVoltageValue {\n"
"    color: #67D5FF;\n"
"    font-weight: 700;\n"
"}\n"
"QPushButton {\n"
"    background-color: #1677D2;\n"
"    color: #FFFFFF;\n"
"    border: 1px solid #278DEB;\n"
"    border-radius: 8px;\n"
"    padding: 9px 16px;\n"
"    min-height: 20px;\n"
"    font-weight: 600;\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: #218BEA;\n"
"    border-color: #65B8FF;\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: #105DA8;\n"
"}\n"
"QPushButton#loadOffButton {\n"
"    background-color: #A93646;\n"
"    border-color: #D14B5D;\n"
"}\n"
"QPushButton#loadOffButton:hover {\n"
"    background-color: #C43D50;\n"
"}\n"
"QPushButton#loadOnButton {\n"
"    background-color: #087F8C;\n"
"    border-color: #16A6B5;\n"
"}\n"
"QPushButton#loadOnButton:hover {\n"
"    background-color: #0A9AAA;\n"
"}\n"
"QComboBox, QSpinBox {\n"
"    background-color: #101B2D;\n"
"    color: #E5EDF7;\n"
"    border: 1px so"
                        "lid #344966;\n"
"    border-radius: 7px;\n"
"    padding: 7px 10px;\n"
"    min-height: 22px;\n"
"}\n"
"QComboBox:hover, QSpinBox:hover {\n"
"    border-color: #3B9FE8;\n"
"}\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #152238;\n"
"    color: #E5EDF7;\n"
"    selection-background-color: #1677D2;\n"
"}\n"
"QPlainTextEdit, QTextEdit {\n"
"    background-color: #0A1424;\n"
"    color: #C8D6E8;\n"
"    border: 1px solid #293A55;\n"
"    border-radius: 8px;\n"
"    padding: 9px;\n"
"    selection-background-color: #1677D2;\n"
"}\n"
"QCheckBox {\n"
"    color: #DCE8F5;\n"
"    spacing: 9px;\n"
"    font-weight: 600;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 17px;\n"
"    height: 17px;\n"
"}\n"
"QCheckBox::indicator:unchecked {\n"
"    background: #101B2D;\n"
"    border: 1px solid #59708E;\n"
"    border-radius: 4px;\n"
"}\n"
"QCheckBox::indicator:checked {\n"
"    background: #1687E8;\n"
"    border: 1px solid #55B7FF;\n"
"    border-radius: 4px;\n"
"}\n"
"QStatusBar {\n"
"    background-color"
                        ": #0A1424;\n"
"    color: #8EA5C0;\n"
"    border-top: 1px solid #293A55;\n"
"}\n"
"\n"
"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.connectionGroup = QGroupBox(self.centralwidget)
        self.connectionGroup.setObjectName(u"connectionGroup")
        self.horizontalLayout_4 = QHBoxLayout(self.connectionGroup)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.portComboBox = QComboBox(self.connectionGroup)
        self.portComboBox.setObjectName(u"portComboBox")

        self.horizontalLayout_4.addWidget(self.portComboBox)

        self.connectButton = QPushButton(self.connectionGroup)
        self.connectButton.setObjectName(u"connectButton")
        self.connectButton.setIconSize(QSize(16, 16))

        self.horizontalLayout_4.addWidget(self.connectButton)


        self.verticalLayout_2.addWidget(self.connectionGroup)

        self.statusGroup = QGroupBox(self.centralwidget)
        self.statusGroup.setObjectName(u"statusGroup")
        self.horizontalLayout_3 = QHBoxLayout(self.statusGroup)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.powerLabel = QLabel(self.statusGroup)
        self.powerLabel.setObjectName(u"powerLabel")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.powerLabel.sizePolicy().hasHeightForWidth())
        self.powerLabel.setSizePolicy(sizePolicy)

        self.horizontalLayout_3.addWidget(self.powerLabel)

        self.powerStatusLabel = QLabel(self.statusGroup)
        self.powerStatusLabel.setObjectName(u"powerStatusLabel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.powerStatusLabel.sizePolicy().hasHeightForWidth())
        self.powerStatusLabel.setSizePolicy(sizePolicy1)
        self.powerStatusLabel.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_3.addWidget(self.powerStatusLabel)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer)


        self.verticalLayout_2.addWidget(self.statusGroup)

        self.voltageGroup = QGroupBox(self.centralwidget)
        self.voltageGroup.setObjectName(u"voltageGroup")
        self.horizontalLayout_2 = QHBoxLayout(self.voltageGroup)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.voltageTitle = QLabel(self.voltageGroup)
        self.voltageTitle.setObjectName(u"voltageTitle")
        sizePolicy.setHeightForWidth(self.voltageTitle.sizePolicy().hasHeightForWidth())
        self.voltageTitle.setSizePolicy(sizePolicy)

        self.horizontalLayout_2.addWidget(self.voltageTitle)

        self.voltageValue = QLabel(self.voltageGroup)
        self.voltageValue.setObjectName(u"voltageValue")
        self.voltageValue.setMinimumSize(QSize(150, 48))
        font = QFont()
        font.setBold(True)
        self.voltageValue.setFont(font)

        self.horizontalLayout_2.addWidget(self.voltageValue)


        self.verticalLayout_2.addWidget(self.voltageGroup)

        self.limitsGroup = QGroupBox(self.centralwidget)
        self.limitsGroup.setObjectName(u"limitsGroup")
        self.horizontalLayout = QHBoxLayout(self.limitsGroup)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.minVoltageLabel = QLabel(self.limitsGroup)
        self.minVoltageLabel.setObjectName(u"minVoltageLabel")
        sizePolicy.setHeightForWidth(self.minVoltageLabel.sizePolicy().hasHeightForWidth())
        self.minVoltageLabel.setSizePolicy(sizePolicy)

        self.horizontalLayout.addWidget(self.minVoltageLabel)

        self.minVoltageInput = QDoubleSpinBox(self.limitsGroup)
        self.minVoltageInput.setObjectName(u"minVoltageInput")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.minVoltageInput.sizePolicy().hasHeightForWidth())
        self.minVoltageInput.setSizePolicy(sizePolicy2)
        self.minVoltageInput.setMinimumSize(QSize(0, 50))
        self.minVoltageInput.setMaximumSize(QSize(110, 16777215))
        font1 = QFont()
        font1.setPointSize(10)
        font1.setBold(True)
        self.minVoltageInput.setFont(font1)
        self.minVoltageInput.setStyleSheet(u"QDoubleSpinBox {\n"
"    background-color: #ffffff;\n"
"    color: #1e293b;\n"
"    border: 2px solid #dbeafe;\n"
"    border-radius: 8px;\n"
"    padding: 8px;\n"
"    font-size: 10pt;\n"
"    font-weight: bold;\n"
"    min-height: 30px;\n"
"}\n"
"\n"
"QDoubleSpinBox:hover {\n"
"    border: 2px solid #93c5fd;\n"
"}\n"
"\n"
"QDoubleSpinBox:focus {\n"
"    border: 2px solid #2563eb;\n"
"}\n"
"QDoubleSpinBox::up-button,\n"
"QDoubleSpinBox::down-button {\n"
"    width: 0px;\n"
"    border: none;\n"
"}")
        self.minVoltageInput.setDecimals(0)
        self.minVoltageInput.setMaximum(300.000000000000000)
        self.minVoltageInput.setValue(198.000000000000000)

        self.horizontalLayout.addWidget(self.minVoltageInput)

        self.saveLimitsButton = QPushButton(self.limitsGroup)
        self.saveLimitsButton.setObjectName(u"saveLimitsButton")
        self.saveLimitsButton.setMaximumSize(QSize(180, 16777215))

        self.horizontalLayout.addWidget(self.saveLimitsButton)

        self.maxVoltageLabel = QLabel(self.limitsGroup)
        self.maxVoltageLabel.setObjectName(u"maxVoltageLabel")
        sizePolicy.setHeightForWidth(self.maxVoltageLabel.sizePolicy().hasHeightForWidth())
        self.maxVoltageLabel.setSizePolicy(sizePolicy)

        self.horizontalLayout.addWidget(self.maxVoltageLabel)

        self.maxVoltageInput = QDoubleSpinBox(self.limitsGroup)
        self.maxVoltageInput.setObjectName(u"maxVoltageInput")
        self.maxVoltageInput.setEnabled(True)
        sizePolicy2.setHeightForWidth(self.maxVoltageInput.sizePolicy().hasHeightForWidth())
        self.maxVoltageInput.setSizePolicy(sizePolicy2)
        self.maxVoltageInput.setMinimumSize(QSize(0, 50))
        self.maxVoltageInput.setMaximumSize(QSize(110, 16777215))
        self.maxVoltageInput.setStyleSheet(u"QDoubleSpinBox {\n"
"    background-color: #ffffff;\n"
"    color: #1e293b;\n"
"    border: 2px solid #dbeafe;\n"
"    border-radius: 8px;\n"
"    padding: 8px;\n"
"    font-size: 10pt;\n"
"    font-weight: bold;\n"
"    min-height: 30px;\n"
"}\n"
"\n"
"QDoubleSpinBox:hover {\n"
"    border: 2px solid #93c5fd;\n"
"}\n"
"\n"
"QDoubleSpinBox:focus {\n"
"    border: 2px solid #2563eb;\n"
"}\n"
"QDoubleSpinBox::up-button,\n"
"QDoubleSpinBox::down-button {\n"
"    width: 0px;\n"
"    border: none;\n"
"}")
        self.maxVoltageInput.setDecimals(1)
        self.maxVoltageInput.setMaximum(400.000000000000000)
        self.maxVoltageInput.setValue(242.000000000000000)

        self.horizontalLayout.addWidget(self.maxVoltageInput)


        self.verticalLayout_2.addWidget(self.limitsGroup)

        self.localGroup = QGroupBox(self.centralwidget)
        self.localGroup.setObjectName(u"localGroup")
        self.horizontalLayout_5 = QHBoxLayout(self.localGroup)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.loadOnButton = QPushButton(self.localGroup)
        self.loadOnButton.setObjectName(u"loadOnButton")
        self.loadOnButton.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_5.addWidget(self.loadOnButton)

        self.autoModeCheckBox = QCheckBox(self.localGroup)
        self.autoModeCheckBox.setObjectName(u"autoModeCheckBox")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.autoModeCheckBox.sizePolicy().hasHeightForWidth())
        self.autoModeCheckBox.setSizePolicy(sizePolicy3)

        self.horizontalLayout_5.addWidget(self.autoModeCheckBox)

        self.loadOffButton = QPushButton(self.localGroup)
        self.loadOffButton.setObjectName(u"loadOffButton")
        self.loadOffButton.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_5.addWidget(self.loadOffButton)


        self.verticalLayout_2.addWidget(self.localGroup)

        self.logGroup = QGroupBox(self.centralwidget)
        self.logGroup.setObjectName(u"logGroup")
        self.horizontalLayout_6 = QHBoxLayout(self.logGroup)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.eventLogButton = QPushButton(self.logGroup)
        self.eventLogButton.setObjectName(u"eventLogButton")

        self.horizontalLayout_6.addWidget(self.eventLogButton)

        self.clearLogButton = QPushButton(self.logGroup)
        self.clearLogButton.setObjectName(u"clearLogButton")

        self.horizontalLayout_6.addWidget(self.clearLogButton)


        self.verticalLayout_2.addWidget(self.logGroup)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u041c\u043e\u043d\u0438\u0442\u043e\u0440\u0438\u043d\u0433 \u044d\u043b\u0435\u043a\u0442\u0440\u043e\u043f\u0438\u0442\u0430\u043d\u0438\u044f", None))
        self.connectionGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0434\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u0435", None))
        self.connectButton.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0434\u043a\u043b\u044e\u0447\u0438\u0442\u044c", None))
        self.statusGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435", None))
        self.powerLabel.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0438\u0442\u0430\u043d\u0438\u044f:", None))
        self.powerStatusLabel.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u043b\u044e\u0447\u0435\u043d\u043e", None))
        self.voltageGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u041c\u043e\u043d\u0438\u0442\u043e\u0440\u0438\u043d\u0433 \u043d\u0430\u043f\u0440\u044f\u0436\u0435\u043d\u0438\u044f", None))
        self.voltageTitle.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u043a\u0443\u0449\u0435\u0435 \u043d\u0430\u043f\u0440\u044f\u0436\u0435\u043d\u0438\u0435:", None))
        self.voltageValue.setText(QCoreApplication.translate("MainWindow", u"220 \u0412", None))
        self.limitsGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043a\u043e\u043d\u0442\u0440\u043e\u043b\u044f", None))
        self.minVoltageLabel.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0438\u0436\u043d\u0438\u0439 \u043f\u0440\u0435\u0434\u0435\u043b:", None))
        self.saveLimitsButton.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0430\u043d\u0438\u0442\u044c \u043f\u0440\u0435\u0434\u0435\u043b\u044b", None))
        self.maxVoltageLabel.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0435\u0440\u0445\u043d\u0438\u0439 \u043f\u0440\u0435\u0434\u0435\u043b:", None))
        self.localGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u0423\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u0435 \u043d\u0430\u0433\u0440\u0443\u0437\u043a\u043e\u0439", None))
        self.loadOnButton.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0434\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u043d\u0430\u0433\u0440\u0443\u0437\u043a\u0443", None))
        self.autoModeCheckBox.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0440\u0435\u0436\u0438\u043c", None))
        self.loadOffButton.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u043b\u044e\u0447\u0438\u0442\u044c \u043d\u0430\u0433\u0440\u0443\u0437\u043a\u0443", None))
        self.logGroup.setTitle(QCoreApplication.translate("MainWindow", u"\u0416\u0443\u0440\u043d\u0430\u043b \u0441\u043e\u0431\u044b\u0442\u0438\u0439", None))
        self.eventLogButton.setText(QCoreApplication.translate("MainWindow", u"\u0416\u0443\u0440\u043d\u0430\u043b \u0441\u043e\u0431\u044b\u0442\u0438\u0439", None))
        self.clearLogButton.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u044c \u0436\u0443\u0440\u043d\u0430\u043b", None))
    # retranslateUi

