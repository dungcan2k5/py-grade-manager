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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_AccountsForm(object):
    def setupUi(self, AccountsForm):
        if not AccountsForm.objectName():
            AccountsForm.setObjectName(u"AccountsForm")
        AccountsForm.resize(1120, 670)
        self.mainLayout = QVBoxLayout(AccountsForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(AccountsForm)
        self.heading.setObjectName(u"heading")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.heading.setFont(font)

        self.mainLayout.addWidget(self.heading)

        self.filters = QHBoxLayout()
        self.filters.setObjectName(u"filters")
        self.searchLabel = QLabel(AccountsForm)
        self.searchLabel.setObjectName(u"searchLabel")

        self.filters.addWidget(self.searchLabel)

        self.search = QLineEdit(AccountsForm)
        self.search.setObjectName(u"search")

        self.filters.addWidget(self.search)

        self.addButton = QPushButton(AccountsForm)
        self.addButton.setObjectName(u"addButton")

        self.filters.addWidget(self.addButton)


        self.mainLayout.addLayout(self.filters)

        self.recordsTable = QTableWidget(AccountsForm)
        if (self.recordsTable.columnCount() < 3):
            self.recordsTable.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.recordsTable.setObjectName(u"recordsTable")
        self.recordsTable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.recordsTable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.recordsTable.setAlternatingRowColors(True)
        self.recordsTable.verticalHeader().setVisible(False)
        self.recordsTable.verticalHeader().setDefaultSectionSize(42)

        self.mainLayout.addWidget(self.recordsTable)

        self.pagination = QHBoxLayout()
        self.pagination.setObjectName(u"pagination")
        self.leftSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.pagination.addItem(self.leftSpace)

        self.previousButton = QPushButton(AccountsForm)
        self.previousButton.setObjectName(u"previousButton")

        self.pagination.addWidget(self.previousButton)

        self.pageLabel = QLabel(AccountsForm)
        self.pageLabel.setObjectName(u"pageLabel")

        self.pagination.addWidget(self.pageLabel)

        self.nextButton = QPushButton(AccountsForm)
        self.nextButton.setObjectName(u"nextButton")

        self.pagination.addWidget(self.nextButton)

        self.rightSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.pagination.addItem(self.rightSpace)

        self.countLabel = QLabel(AccountsForm)
        self.countLabel.setObjectName(u"countLabel")

        self.pagination.addWidget(self.countLabel)


        self.mainLayout.addLayout(self.pagination)


        self.retranslateUi(AccountsForm)

        QMetaObject.connectSlotsByName(AccountsForm)
    # setupUi

    def retranslateUi(self, AccountsForm):
        AccountsForm.setWindowTitle(QCoreApplication.translate("AccountsForm", u"Qu\u1ea3n l\u00fd T\u00e0i kho\u1ea3n", None))
        self.heading.setText(QCoreApplication.translate("AccountsForm", u"Qu\u1ea3n l\u00fd T\u00e0i kho\u1ea3n", None))
        self.searchLabel.setText(QCoreApplication.translate("AccountsForm", u"T\u00ecm ki\u1ebfm", None))
        self.search.setPlaceholderText(QCoreApplication.translate("AccountsForm", u"Nh\u1eadp t\u1eeb kh\u00f3a", None))
        self.addButton.setText(QCoreApplication.translate("AccountsForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
        ___qtablewidgetitem = self.recordsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("AccountsForm", u"STT", None))
        ___qtablewidgetitem1 = self.recordsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("AccountsForm", u"T\u00ean \u0111\u0103ng nh\u1eadp", None))
        ___qtablewidgetitem2 = self.recordsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("AccountsForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        self.previousButton.setText(QCoreApplication.translate("AccountsForm", u"Trang tr\u01b0\u1edbc", None))
        self.pageLabel.setText(QCoreApplication.translate("AccountsForm", u"Trang 1/1", None))
        self.nextButton.setText(QCoreApplication.translate("AccountsForm", u"Trang sau", None))
        self.countLabel.setText(QCoreApplication.translate("AccountsForm", u"Kh\u00f4ng c\u00f3 d\u1eef li\u1ec7u", None))
    # retranslateUi

