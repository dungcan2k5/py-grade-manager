# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'accounts.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_AccountsForm(object):
    def setupUi(self, AccountsForm):
        if not AccountsForm.objectName():
            AccountsForm.setObjectName(u"AccountsForm")
        AccountsForm.resize(1040, 640)
        self.outerLayout = QVBoxLayout(AccountsForm)
        self.outerLayout.setObjectName(u"outerLayout")
        self.outerLayout.setContentsMargins(0, 0, 0, 0)
        self.cardFrame = QFrame(AccountsForm)
        self.cardFrame.setObjectName(u"cardFrame")
        self.cardLayout = QVBoxLayout(self.cardFrame)
        self.cardLayout.setSpacing(12)
        self.cardLayout.setObjectName(u"cardLayout")
        self.cardLayout.setContentsMargins(18, 16, 18, 14)
        self.noticeBanner = QLabel(self.cardFrame)
        self.noticeBanner.setObjectName(u"noticeBanner")
        self.noticeBanner.setVisible(False)

        self.cardLayout.addWidget(self.noticeBanner)

        self.toolbarLayout = QHBoxLayout()
        self.toolbarLayout.setSpacing(12)
        self.toolbarLayout.setObjectName(u"toolbarLayout")
        self.searchGroup = QVBoxLayout()
        self.searchGroup.setSpacing(4)
        self.searchGroup.setObjectName(u"searchGroup")
        self.searchLabel = QLabel(self.cardFrame)
        self.searchLabel.setObjectName(u"searchLabel")

        self.searchGroup.addWidget(self.searchLabel)

        self.search = QLineEdit(self.cardFrame)
        self.search.setObjectName(u"search")
        self.search.setClearButtonEnabled(True)

        self.searchGroup.addWidget(self.search)


        self.toolbarLayout.addLayout(self.searchGroup)

        self.addGroup = QVBoxLayout()
        self.addGroup.setSpacing(4)
        self.addGroup.setObjectName(u"addGroup")
        self.addSpacerLabel = QLabel(self.cardFrame)
        self.addSpacerLabel.setObjectName(u"addSpacerLabel")

        self.addGroup.addWidget(self.addSpacerLabel)

        self.addButton = QPushButton(self.cardFrame)
        self.addButton.setObjectName(u"addButton")
        self.addButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.addGroup.addWidget(self.addButton)


        self.toolbarLayout.addLayout(self.addGroup)

        self.toolbarLayout.setStretch(0, 1)

        self.cardLayout.addLayout(self.toolbarLayout)

        self.recordsTable = QTableWidget(self.cardFrame)
        if (self.recordsTable.columnCount() < 6):
            self.recordsTable.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.recordsTable.setObjectName(u"recordsTable")
        self.recordsTable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.recordsTable.setSelectionMode(QAbstractItemView.NoSelection)
        self.recordsTable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.recordsTable.setAlternatingRowColors(False)
        self.recordsTable.setShowGrid(False)
        self.recordsTable.verticalHeader().setVisible(False)
        self.recordsTable.verticalHeader().setDefaultSectionSize(40)

        self.cardLayout.addWidget(self.recordsTable)

        self.paginationRow = QHBoxLayout()
        self.paginationRow.setObjectName(u"paginationRow")
        self.leftSpace = QSpacerItem(40, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.paginationRow.addItem(self.leftSpace)

        self.paginationContainer = QWidget(self.cardFrame)
        self.paginationContainer.setObjectName(u"paginationContainer")
        self.paginationLayout = QHBoxLayout(self.paginationContainer)
        self.paginationLayout.setSpacing(4)
        self.paginationLayout.setObjectName(u"paginationLayout")
        self.paginationLayout.setContentsMargins(0, 0, 0, 0)

        self.paginationRow.addWidget(self.paginationContainer)

        self.rightSpace = QSpacerItem(40, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.paginationRow.addItem(self.rightSpace)

        self.countLabel = QLabel(self.cardFrame)
        self.countLabel.setObjectName(u"countLabel")

        self.paginationRow.addWidget(self.countLabel)


        self.cardLayout.addLayout(self.paginationRow)


        self.outerLayout.addWidget(self.cardFrame)


        self.retranslateUi(AccountsForm)

        QMetaObject.connectSlotsByName(AccountsForm)
    # setupUi

    def retranslateUi(self, AccountsForm):
        AccountsForm.setWindowTitle(QCoreApplication.translate("AccountsForm", u"Qu\u1ea3n l\u00fd T\u00e0i kho\u1ea3n", None))
        self.noticeBanner.setText(QCoreApplication.translate("AccountsForm", u"Ch\u1ebf \u0111\u1ed9 ch\u1ec9 xem: Ch\u1ec9 t\u00e0i kho\u1ea3n Admin m\u1edbi c\u00f3 quy\u1ec1n t\u1ea1o ho\u1eb7c x\u00f3a t\u00e0i kho\u1ea3n trong qu\u1ea3n tr\u1ecb.", None))
        self.searchLabel.setText(QCoreApplication.translate("AccountsForm", u"T\u00ecm ki\u1ebfm t\u00e0i kho\u1ea3n:", None))
        self.searchLabel.setProperty(u"class", QCoreApplication.translate("AccountsForm", u"fieldLabel", None))
        self.search.setPlaceholderText(QCoreApplication.translate("AccountsForm", u"T\u00ecm theo T\u00ean \u0111\u0103ng nh\u1eadp, H\u1ecd t\u00ean ho\u1eb7c Vai tr\u00f2...", None))
        self.addSpacerLabel.setText("")
        self.addSpacerLabel.setProperty(u"class", QCoreApplication.translate("AccountsForm", u"fieldLabel", None))
        self.addButton.setText(QCoreApplication.translate("AccountsForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
        self.addButton.setProperty(u"variant", QCoreApplication.translate("AccountsForm", u"primary", None))
        ___qtablewidgetitem = self.recordsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("AccountsForm", u"STT", None))
        ___qtablewidgetitem1 = self.recordsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("AccountsForm", u"T\u00ean \u0111\u0103ng nh\u1eadp", None))
        ___qtablewidgetitem2 = self.recordsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("AccountsForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        ___qtablewidgetitem3 = self.recordsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("AccountsForm", u"Vai tr\u00f2", None))
        ___qtablewidgetitem4 = self.recordsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("AccountsForm", u"M\u00f4n \u0111\u01b0\u1ee3c ph\u00e2n c\u00f4ng", None))
        ___qtablewidgetitem5 = self.recordsTable.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("AccountsForm", u"Thao t\u00e1c", None))
        self.countLabel.setText(QCoreApplication.translate("AccountsForm", u"Kh\u00f4ng c\u00f3 d\u1eef li\u1ec7u", None))
    # retranslateUi

