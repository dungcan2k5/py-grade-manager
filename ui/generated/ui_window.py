# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'window.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QListWidget,
    QListWidgetItem, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_WindowForm(object):
    def setupUi(self, WindowForm):
        if not WindowForm.objectName():
            WindowForm.setObjectName(u"WindowForm")
        WindowForm.resize(1120, 670)
        self.mainLayout = QHBoxLayout(WindowForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.sidebar = QVBoxLayout()
        self.sidebar.setObjectName(u"sidebar")
        self.brand = QLabel(WindowForm)
        self.brand.setObjectName(u"brand")

        self.sidebar.addWidget(self.brand)

        self.menu = QListWidget(WindowForm)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        self.menu.setObjectName(u"menu")
        self.menu.setMinimumSize(QSize(200, 0))
        self.menu.setMaximumSize(QSize(200, 16777215))
        self.menu.setSpacing(5)

        self.sidebar.addWidget(self.menu)

        self.userLabel = QLabel(WindowForm)
        self.userLabel.setObjectName(u"userLabel")

        self.sidebar.addWidget(self.userLabel)

        self.helpButton = QPushButton(WindowForm)
        self.helpButton.setObjectName(u"helpButton")

        self.sidebar.addWidget(self.helpButton)

        self.logoutButton = QPushButton(WindowForm)
        self.logoutButton.setObjectName(u"logoutButton")

        self.sidebar.addWidget(self.logoutButton)


        self.mainLayout.addLayout(self.sidebar)

        self.pageContainer = QWidget(WindowForm)
        self.pageContainer.setObjectName(u"pageContainer")
        self.pageLayout = QVBoxLayout(self.pageContainer)
        self.pageLayout.setObjectName(u"pageLayout")
        self.pageLayout.setContentsMargins(0, 0, 0, 0)

        self.mainLayout.addWidget(self.pageContainer)


        self.retranslateUi(WindowForm)

        QMetaObject.connectSlotsByName(WindowForm)
    # setupUi

    def retranslateUi(self, WindowForm):
        WindowForm.setWindowTitle(QCoreApplication.translate("WindowForm", u"Qu\u1ea3n l\u00fd \u0111i\u1ec3m thi", None))
        self.brand.setText(QCoreApplication.translate("WindowForm", u"Qu\u1ea3n l\u00fd \u0111i\u1ec3m thi", None))

        __sortingEnabled = self.menu.isSortingEnabled()
        self.menu.setSortingEnabled(False)
        ___qlistwidgetitem = self.menu.item(0)
        ___qlistwidgetitem.setText(QCoreApplication.translate("WindowForm", u"Qu\u1ea3n l\u00fd & Nh\u1eadp \u0111i\u1ec3m", None))
        ___qlistwidgetitem1 = self.menu.item(1)
        ___qlistwidgetitem1.setText(QCoreApplication.translate("WindowForm", u"Ca thi & Ph\u00f2ng thi", None))
        ___qlistwidgetitem2 = self.menu.item(2)
        ___qlistwidgetitem2.setText(QCoreApplication.translate("WindowForm", u"Danh s\u00e1ch Sinh vi\u00ean", None))
        ___qlistwidgetitem3 = self.menu.item(3)
        ___qlistwidgetitem3.setText(QCoreApplication.translate("WindowForm", u"Danh m\u1ee5c M\u00f4n thi", None))
        ___qlistwidgetitem4 = self.menu.item(4)
        ___qlistwidgetitem4.setText(QCoreApplication.translate("WindowForm", u"Th\u1ed1ng k\u00ea & B\u00e1o c\u00e1o", None))
        ___qlistwidgetitem5 = self.menu.item(5)
        ___qlistwidgetitem5.setText(QCoreApplication.translate("WindowForm", u"Qu\u1ea3n l\u00fd T\u00e0i kho\u1ea3n", None))
        self.menu.setSortingEnabled(__sortingEnabled)

        self.userLabel.setText(QCoreApplication.translate("WindowForm", u"Ng\u01b0\u1eddi d\u00f9ng", None))
        self.helpButton.setText(QCoreApplication.translate("WindowForm", u"H\u01b0\u1edbng d\u1eabn", None))
        self.logoutButton.setText(QCoreApplication.translate("WindowForm", u"\u0110\u0103ng xu\u1ea5t", None))
    # retranslateUi

