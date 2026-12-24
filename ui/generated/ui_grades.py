# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'grades.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_GradesForm(object):
    def setupUi(self, GradesForm):
        if not GradesForm.objectName():
            GradesForm.setObjectName(u"GradesForm")
        GradesForm.resize(1120, 670)
        self.mainLayout = QVBoxLayout(GradesForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(GradesForm)
        self.heading.setObjectName(u"heading")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.heading.setFont(font)

        self.mainLayout.addWidget(self.heading)

        self.filters = QHBoxLayout()
        self.filters.setObjectName(u"filters")
        self.searchLabel = QLabel(GradesForm)
        self.searchLabel.setObjectName(u"searchLabel")

        self.filters.addWidget(self.searchLabel)

        self.search = QLineEdit(GradesForm)
        self.search.setObjectName(u"search")

        self.filters.addWidget(self.search)

        self.sessionLabel = QLabel(GradesForm)
        self.sessionLabel.setObjectName(u"sessionLabel")

        self.filters.addWidget(self.sessionLabel)

        self.sessionCombo = QComboBox(GradesForm)
        self.sessionCombo.setObjectName(u"sessionCombo")

        self.filters.addWidget(self.sessionCombo)

        self.sortLabel = QLabel(GradesForm)
        self.sortLabel.setObjectName(u"sortLabel")

        self.filters.addWidget(self.sortLabel)

        self.sortCombo = QComboBox(GradesForm)
        self.sortCombo.addItem("")
        self.sortCombo.addItem("")
        self.sortCombo.addItem("")
        self.sortCombo.addItem("")
        self.sortCombo.setObjectName(u"sortCombo")

        self.filters.addWidget(self.sortCombo)

        self.filters.setStretch(1, 1)
        self.filters.setStretch(3, 2)

        self.mainLayout.addLayout(self.filters)

        self.actions = QHBoxLayout()
        self.actions.setObjectName(u"actions")
        self.addButton = QPushButton(GradesForm)
        self.addButton.setObjectName(u"addButton")

        self.actions.addWidget(self.addButton)

        self.saveButton = QPushButton(GradesForm)
        self.saveButton.setObjectName(u"saveButton")

        self.actions.addWidget(self.saveButton)

        self.lockButton = QPushButton(GradesForm)
        self.lockButton.setObjectName(u"lockButton")

        self.actions.addWidget(self.lockButton)

        self.selectAll = QCheckBox(GradesForm)
        self.selectAll.setObjectName(u"selectAll")

        self.actions.addWidget(self.selectAll)

        self.actionSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.actions.addItem(self.actionSpace)

        self.pdfButton = QPushButton(GradesForm)
        self.pdfButton.setObjectName(u"pdfButton")

        self.actions.addWidget(self.pdfButton)

        self.excelButton = QPushButton(GradesForm)
        self.excelButton.setObjectName(u"excelButton")

        self.actions.addWidget(self.excelButton)


        self.mainLayout.addLayout(self.actions)

        self.recordsTable = QTableWidget(GradesForm)
        if (self.recordsTable.columnCount() < 10):
            self.recordsTable.setColumnCount(10)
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
        __qtablewidgetitem7 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(8, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.recordsTable.setHorizontalHeaderItem(9, __qtablewidgetitem9)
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

        self.previousButton = QPushButton(GradesForm)
        self.previousButton.setObjectName(u"previousButton")

        self.pagination.addWidget(self.previousButton)

        self.pageLabel = QLabel(GradesForm)
        self.pageLabel.setObjectName(u"pageLabel")

        self.pagination.addWidget(self.pageLabel)

        self.nextButton = QPushButton(GradesForm)
        self.nextButton.setObjectName(u"nextButton")

        self.pagination.addWidget(self.nextButton)

        self.rightSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.pagination.addItem(self.rightSpace)

        self.countLabel = QLabel(GradesForm)
        self.countLabel.setObjectName(u"countLabel")

        self.pagination.addWidget(self.countLabel)


        self.mainLayout.addLayout(self.pagination)


        self.retranslateUi(GradesForm)

        QMetaObject.connectSlotsByName(GradesForm)
    # setupUi

    def retranslateUi(self, GradesForm):
        GradesForm.setWindowTitle(QCoreApplication.translate("GradesForm", u"Qu\u1ea3n l\u00fd & Nh\u1eadp \u0111i\u1ec3m", None))
        self.heading.setText(QCoreApplication.translate("GradesForm", u"Qu\u1ea3n l\u00fd & Nh\u1eadp \u0111i\u1ec3m", None))
        self.searchLabel.setText(QCoreApplication.translate("GradesForm", u"T\u00ecm ki\u1ebfm", None))
        self.search.setPlaceholderText(QCoreApplication.translate("GradesForm", u"M\u00e3 SV ho\u1eb7c h\u1ecd t\u00ean", None))
        self.sessionLabel.setText(QCoreApplication.translate("GradesForm", u"Ca thi", None))
        self.sortLabel.setText(QCoreApplication.translate("GradesForm", u"S\u1eafp x\u1ebfp", None))
        self.sortCombo.setItemText(0, QCoreApplication.translate("GradesForm", u"M\u00e3 SV", None))
        self.sortCombo.setItemText(1, QCoreApplication.translate("GradesForm", u"\u0110i\u1ec3m gi\u1ea3m d\u1ea7n", None))
        self.sortCombo.setItemText(2, QCoreApplication.translate("GradesForm", u"\u0110i\u1ec3m t\u0103ng d\u1ea7n", None))
        self.sortCombo.setItemText(3, QCoreApplication.translate("GradesForm", u"H\u1ecd v\u00e0 t\u00ean", None))

        self.addButton.setText(QCoreApplication.translate("GradesForm", u"Nh\u1eadp \u0111i\u1ec3m", None))
        self.saveButton.setText(QCoreApplication.translate("GradesForm", u"L\u01b0u thay \u0111\u1ed5i", None))
        self.lockButton.setText(QCoreApplication.translate("GradesForm", u"Kh\u00f3a b\u1ea3ng \u0111i\u1ec3m", None))
        self.selectAll.setText(QCoreApplication.translate("GradesForm", u"Ch\u1ecdn c\u1ea3 trang", None))
        self.pdfButton.setText(QCoreApplication.translate("GradesForm", u"Xu\u1ea5t PDF", None))
        self.excelButton.setText(QCoreApplication.translate("GradesForm", u"Xu\u1ea5t Excel", None))
        ___qtablewidgetitem = self.recordsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem.setText(QCoreApplication.translate("GradesForm", u"STT", None))
        ___qtablewidgetitem1 = self.recordsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("GradesForm", u"M\u00e3 SV", None))
        ___qtablewidgetitem2 = self.recordsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("GradesForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        ___qtablewidgetitem3 = self.recordsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("GradesForm", u"M\u00f4n thi", None))
        ___qtablewidgetitem4 = self.recordsTable.horizontalHeaderItem(5)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("GradesForm", u"Ca thi (Ph\u00f2ng - Ng\u00e0y - Gi\u1edd)", None))
        ___qtablewidgetitem5 = self.recordsTable.horizontalHeaderItem(6)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("GradesForm", u"\u0110i\u1ec3m thi", None))
        ___qtablewidgetitem6 = self.recordsTable.horizontalHeaderItem(7)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("GradesForm", u"Ng\u01b0\u1eddi nh\u1eadp", None))
        ___qtablewidgetitem7 = self.recordsTable.horizontalHeaderItem(8)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("GradesForm", u"Tr\u1ea1ng th\u00e1i", None))
        ___qtablewidgetitem8 = self.recordsTable.horizontalHeaderItem(9)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("GradesForm", u"Thao t\u00e1c", None))
        self.previousButton.setText(QCoreApplication.translate("GradesForm", u"Trang tr\u01b0\u1edbc", None))
        self.pageLabel.setText(QCoreApplication.translate("GradesForm", u"Trang 1/1", None))
        self.nextButton.setText(QCoreApplication.translate("GradesForm", u"Trang sau", None))
        self.countLabel.setText(QCoreApplication.translate("GradesForm", u"Kh\u00f4ng c\u00f3 d\u1eef li\u1ec7u", None))
    # retranslateUi

