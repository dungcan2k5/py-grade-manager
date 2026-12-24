# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sessions.ui'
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

class Ui_SessionsForm(object):
    def setupUi(self, SessionsForm):
        if not SessionsForm.objectName():
            SessionsForm.setObjectName(u"SessionsForm")
        SessionsForm.resize(1120, 670)
        self.mainLayout = QVBoxLayout(SessionsForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(SessionsForm)
        self.heading.setObjectName(u"heading")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.heading.setFont(font)

        self.mainLayout.addWidget(self.heading)

        self.filters = QHBoxLayout()
        self.filters.setObjectName(u"filters")
        self.searchLabel = QLabel(SessionsForm)
        self.searchLabel.setObjectName(u"searchLabel")

        self.filters.addWidget(self.searchLabel)

        self.search = QLineEdit(SessionsForm)
        self.search.setObjectName(u"search")

        self.filters.addWidget(self.search)

        self.addButton = QPushButton(SessionsForm)
        self.addButton.setObjectName(u"addButton")

        self.filters.addWidget(self.addButton)


        self.mainLayout.addLayout(self.filters)

        self.recordsTable = QTableWidget(SessionsForm)
        if (self.recordsTable.columnCount() < 7):
            self.recordsTable.setColumnCount(7)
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
        __qtablewidgetitem6 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(6, __qtablewidgetitem6)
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

        self.previousButton = QPushButton(SessionsForm)
        self.previousButton.setObjectName(u"previousButton")

        self.pagination.addWidget(self.previousButton)

        self.pageLabel = QLabel(SessionsForm)
        self.pageLabel.setObjectName(u"pageLabel")

        self.pagination.addWidget(self.pageLabel)

        self.nextButton = QPushButton(SessionsForm)
        self.nextButton.setObjectName(u"nextButton")

        self.pagination.addWidget(self.nextButton)

        self.rightSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.pagination.addItem(self.rightSpace)

        self.countLabel = QLabel(SessionsForm)
        self.countLabel.setObjectName(u"countLabel")

        self.pagination.addWidget(self.countLabel)


        self.mainLayout.addLayout(self.pagination)


        self.retranslateUi(SessionsForm)

        QMetaObject.connectSlotsByName(SessionsForm)
    # setupUi

    def retranslateUi(self, SessionsForm):
        SessionsForm.setWindowTitle(QCoreApplication.translate("SessionsForm", u"Ca thi & Ph\u00f2ng thi", None))
        self.heading.setText(QCoreApplication.translate("SessionsForm", u"Ca thi & Ph\u00f2ng thi", None))
        self.searchLabel.setText(QCoreApplication.translate("SessionsForm", u"T\u00ecm ki\u1ebfm", None))
        self.search.setPlaceholderText(QCoreApplication.translate("SessionsForm", u"Nh\u1eadp t\u1eeb kh\u00f3a", None))
        self.addButton.setText(QCoreApplication.translate("SessionsForm", u"Th\u00eam m\u1edbi", None))
        ___qtablewidgetitem = self.recordsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("SessionsForm", u"STT", None))
        ___qtablewidgetitem1 = self.recordsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("SessionsForm", u"M\u00e3 ca", None))
        ___qtablewidgetitem2 = self.recordsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("SessionsForm", u"M\u00f4n thi", None))
        ___qtablewidgetitem3 = self.recordsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("SessionsForm", u"Ca thi", None))
        ___qtablewidgetitem4 = self.recordsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("SessionsForm", u"Ph\u00f2ng", None))
        ___qtablewidgetitem5 = self.recordsTable.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("SessionsForm", u"Ng\u00e0y gi\u1edd", None))
        ___qtablewidgetitem6 = self.recordsTable.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("SessionsForm", u"Thao t\u00e1c", None))
        self.previousButton.setText(QCoreApplication.translate("SessionsForm", u"Trang tr\u01b0\u1edbc", None))
        self.pageLabel.setText(QCoreApplication.translate("SessionsForm", u"Trang 1/1", None))
        self.nextButton.setText(QCoreApplication.translate("SessionsForm", u"Trang sau", None))
        self.countLabel.setText(QCoreApplication.translate("SessionsForm", u"Kh\u00f4ng c\u00f3 d\u1eef li\u1ec7u", None))
    # retranslateUi

