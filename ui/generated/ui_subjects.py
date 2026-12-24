# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'subjects.ui'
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

class Ui_SubjectsForm(object):
    def setupUi(self, SubjectsForm):
        if not SubjectsForm.objectName():
            SubjectsForm.setObjectName(u"SubjectsForm")
        SubjectsForm.resize(1120, 670)
        self.mainLayout = QVBoxLayout(SubjectsForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(SubjectsForm)
        self.heading.setObjectName(u"heading")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.heading.setFont(font)

        self.mainLayout.addWidget(self.heading)

        self.filters = QHBoxLayout()
        self.filters.setObjectName(u"filters")
        self.searchLabel = QLabel(SubjectsForm)
        self.searchLabel.setObjectName(u"searchLabel")

        self.filters.addWidget(self.searchLabel)

        self.search = QLineEdit(SubjectsForm)
        self.search.setObjectName(u"search")

        self.filters.addWidget(self.search)

        self.addButton = QPushButton(SubjectsForm)
        self.addButton.setObjectName(u"addButton")

        self.filters.addWidget(self.addButton)


        self.mainLayout.addLayout(self.filters)

        self.recordsTable = QTableWidget(SubjectsForm)
        if (self.recordsTable.columnCount() < 4):
            self.recordsTable.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(3, __qtablewidgetitem3)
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

        self.previousButton = QPushButton(SubjectsForm)
        self.previousButton.setObjectName(u"previousButton")

        self.pagination.addWidget(self.previousButton)

        self.pageLabel = QLabel(SubjectsForm)
        self.pageLabel.setObjectName(u"pageLabel")

        self.pagination.addWidget(self.pageLabel)

        self.nextButton = QPushButton(SubjectsForm)
        self.nextButton.setObjectName(u"nextButton")

        self.pagination.addWidget(self.nextButton)

        self.rightSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.pagination.addItem(self.rightSpace)

        self.countLabel = QLabel(SubjectsForm)
        self.countLabel.setObjectName(u"countLabel")

        self.pagination.addWidget(self.countLabel)


        self.mainLayout.addLayout(self.pagination)


        self.retranslateUi(SubjectsForm)

        QMetaObject.connectSlotsByName(SubjectsForm)
    # setupUi

    def retranslateUi(self, SubjectsForm):
        SubjectsForm.setWindowTitle(QCoreApplication.translate("SubjectsForm", u"Danh m\u1ee5c M\u00f4n thi", None))
        self.heading.setText(QCoreApplication.translate("SubjectsForm", u"Danh m\u1ee5c M\u00f4n thi", None))
        self.searchLabel.setText(QCoreApplication.translate("SubjectsForm", u"T\u00ecm ki\u1ebfm", None))
        self.search.setPlaceholderText(QCoreApplication.translate("SubjectsForm", u"Nh\u1eadp t\u1eeb kh\u00f3a", None))
        self.addButton.setText(QCoreApplication.translate("SubjectsForm", u"Th\u00eam m\u1edbi", None))
        ___qtablewidgetitem = self.recordsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("SubjectsForm", u"STT", None))
        ___qtablewidgetitem1 = self.recordsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("SubjectsForm", u"M\u00e3 m\u00f4n", None))
        ___qtablewidgetitem2 = self.recordsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("SubjectsForm", u"T\u00ean m\u00f4n thi", None))
        ___qtablewidgetitem3 = self.recordsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("SubjectsForm", u"Thao t\u00e1c", None))
        self.previousButton.setText(QCoreApplication.translate("SubjectsForm", u"Trang tr\u01b0\u1edbc", None))
        self.pageLabel.setText(QCoreApplication.translate("SubjectsForm", u"Trang 1/1", None))
        self.nextButton.setText(QCoreApplication.translate("SubjectsForm", u"Trang sau", None))
        self.countLabel.setText(QCoreApplication.translate("SubjectsForm", u"Kh\u00f4ng c\u00f3 d\u1eef li\u1ec7u", None))
    # retranslateUi

