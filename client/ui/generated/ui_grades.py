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
    QFrame, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_GradesForm(object):
    def setupUi(self, GradesForm):
        if not GradesForm.objectName():
            GradesForm.setObjectName(u"GradesForm")
        GradesForm.resize(1040, 640)
        self.outerLayout = QVBoxLayout(GradesForm)
        self.outerLayout.setSpacing(0)
        self.outerLayout.setObjectName(u"outerLayout")
        self.outerLayout.setContentsMargins(0, 0, 0, 0)
        self.cardFrame = QFrame(GradesForm)
        self.cardFrame.setObjectName(u"cardFrame")
        self.cardLayout = QVBoxLayout(self.cardFrame)
        self.cardLayout.setSpacing(12)
        self.cardLayout.setObjectName(u"cardLayout")
        self.cardLayout.setContentsMargins(18, 16, 18, 14)
        self.noticeBanner = QLabel(self.cardFrame)
        self.noticeBanner.setObjectName(u"noticeBanner")
        self.noticeBanner.setWordWrap(True)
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
        self.search.setMinimumSize(QSize(240, 0))
        self.search.setClearButtonEnabled(True)

        self.searchGroup.addWidget(self.search)


        self.toolbarLayout.addLayout(self.searchGroup)

        self.subjectGroup = QVBoxLayout()
        self.subjectGroup.setSpacing(4)
        self.subjectGroup.setObjectName(u"subjectGroup")
        self.subjectLabel = QLabel(self.cardFrame)
        self.subjectLabel.setObjectName(u"subjectLabel")

        self.subjectGroup.addWidget(self.subjectLabel)

        self.subjectCombo = QComboBox(self.cardFrame)
        self.subjectCombo.setObjectName(u"subjectCombo")

        self.subjectGroup.addWidget(self.subjectCombo)


        self.toolbarLayout.addLayout(self.subjectGroup)

        self.sortGroup = QVBoxLayout()
        self.sortGroup.setSpacing(4)
        self.sortGroup.setObjectName(u"sortGroup")
        self.sortLabel = QLabel(self.cardFrame)
        self.sortLabel.setObjectName(u"sortLabel")

        self.sortGroup.addWidget(self.sortLabel)

        self.sortCombo = QComboBox(self.cardFrame)
        self.sortCombo.setObjectName(u"sortCombo")

        self.sortGroup.addWidget(self.sortCombo)


        self.toolbarLayout.addLayout(self.sortGroup)

        self.actionsGroup = QVBoxLayout()
        self.actionsGroup.setSpacing(4)
        self.actionsGroup.setObjectName(u"actionsGroup")
        self.actionsSpacerLabel = QLabel(self.cardFrame)
        self.actionsSpacerLabel.setObjectName(u"actionsSpacerLabel")

        self.actionsGroup.addWidget(self.actionsSpacerLabel)

        self.actionButtons = QHBoxLayout()
        self.actionButtons.setSpacing(8)
        self.actionButtons.setObjectName(u"actionButtons")
        self.addButton = QPushButton(self.cardFrame)
        self.addButton.setObjectName(u"addButton")
        self.addButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.actionButtons.addWidget(self.addButton)

        self.refreshButton = QPushButton(self.cardFrame)
        self.refreshButton.setObjectName(u"refreshButton")
        self.refreshButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.actionButtons.addWidget(self.refreshButton)

        self.pdfButton = QPushButton(self.cardFrame)
        self.pdfButton.setObjectName(u"pdfButton")
        self.pdfButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.actionButtons.addWidget(self.pdfButton)

        self.excelButton = QPushButton(self.cardFrame)
        self.excelButton.setObjectName(u"excelButton")
        self.excelButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.actionButtons.addWidget(self.excelButton)


        self.actionsGroup.addLayout(self.actionButtons)


        self.toolbarLayout.addLayout(self.actionsGroup)

        self.toolbarLayout.setStretch(0, 4)
        self.toolbarLayout.setStretch(1, 3)
        self.toolbarLayout.setStretch(2, 2)

        self.cardLayout.addLayout(self.toolbarLayout)

        self.subToolbar = QHBoxLayout()
        self.subToolbar.setObjectName(u"subToolbar")
        self.selectAll = QCheckBox(self.cardFrame)
        self.selectAll.setObjectName(u"selectAll")

        self.subToolbar.addWidget(self.selectAll)

        self.subSpacer = QSpacerItem(20, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.subToolbar.addItem(self.subSpacer)

        self.hintLabel = QLabel(self.cardFrame)
        self.hintLabel.setObjectName(u"hintLabel")

        self.subToolbar.addWidget(self.hintLabel)


        self.cardLayout.addLayout(self.subToolbar)

        self.recordsTable = QTableWidget(self.cardFrame)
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


        self.retranslateUi(GradesForm)

        QMetaObject.connectSlotsByName(GradesForm)
    # setupUi

    def retranslateUi(self, GradesForm):
        GradesForm.setWindowTitle(QCoreApplication.translate("GradesForm", u"Qu\u1ea3n l\u00fd & Nh\u1eadp \u0111i\u1ec3m", None))
        self.noticeBanner.setText("")
        self.searchLabel.setText(QCoreApplication.translate("GradesForm", u"T\u00ecm ki\u1ebfm:", None))
        self.searchLabel.setProperty(u"class", QCoreApplication.translate("GradesForm", u"fieldLabel", None))
        self.search.setPlaceholderText(QCoreApplication.translate("GradesForm", u"T\u00ecm theo M\u00e3 SV, H\u1ecd t\u00ean, M\u00e3 m\u00f4n ho\u1eb7c T\u00ean m\u00f4n...", None))
        self.subjectLabel.setText(QCoreApplication.translate("GradesForm", u"M\u00f4n h\u1ecdc:", None))
        self.subjectLabel.setProperty(u"class", QCoreApplication.translate("GradesForm", u"fieldLabel", None))
        self.sortLabel.setText(QCoreApplication.translate("GradesForm", u"S\u1eafp x\u1ebfp nhanh:", None))
        self.sortLabel.setProperty(u"class", QCoreApplication.translate("GradesForm", u"fieldLabel", None))
        self.actionsSpacerLabel.setText("")
        self.actionsSpacerLabel.setProperty(u"class", QCoreApplication.translate("GradesForm", u"fieldLabel", None))
        self.addButton.setText(QCoreApplication.translate("GradesForm", u"Nh\u1eadp \u0111i\u1ec3m", None))
        self.addButton.setProperty(u"variant", QCoreApplication.translate("GradesForm", u"primary", None))
        self.refreshButton.setText(QCoreApplication.translate("GradesForm", u"L\u00e0m m\u1edbi", None))
        self.refreshButton.setProperty(u"variant", QCoreApplication.translate("GradesForm", u"success", None))
        self.pdfButton.setText(QCoreApplication.translate("GradesForm", u"Xu\u1ea5t PDF", None))
        self.pdfButton.setProperty(u"variant", QCoreApplication.translate("GradesForm", u"outline-pdf", None))
        self.excelButton.setText(QCoreApplication.translate("GradesForm", u"Xu\u1ea5t Excel", None))
        self.excelButton.setProperty(u"variant", QCoreApplication.translate("GradesForm", u"outline-excel", None))
        self.selectAll.setText(QCoreApplication.translate("GradesForm", u"Ch\u1ecdn t\u1ea5t c\u1ea3 trang n\u00e0y", None))
        self.hintLabel.setText(QCoreApplication.translate("GradesForm", u"Nh\u1ea5n ti\u00eau \u0111\u1ec1 c\u1ed9t \u0111\u1ec3 s\u1eafp x\u1ebfp t\u0103ng/gi\u1ea3m d\u1ea7n  \u2022  D\u00f2ng m\u00e0u \u0111\u1ecf: Sinh vi\u00ean b\u1ecb c\u1ea5m thi", None))
        ___qtablewidgetitem = self.recordsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem.setText(QCoreApplication.translate("GradesForm", u"STT", None))
        ___qtablewidgetitem1 = self.recordsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("GradesForm", u"M\u00e3 SV", None))
        ___qtablewidgetitem2 = self.recordsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("GradesForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        ___qtablewidgetitem3 = self.recordsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("GradesForm", u"M\u00e3 m\u00f4n", None))
        ___qtablewidgetitem4 = self.recordsTable.horizontalHeaderItem(5)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("GradesForm", u"T\u00ean m\u00f4n h\u1ecdc", None))
        ___qtablewidgetitem5 = self.recordsTable.horizontalHeaderItem(6)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("GradesForm", u"\u0110i\u1ec3m thi", None))
        ___qtablewidgetitem6 = self.recordsTable.horizontalHeaderItem(7)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("GradesForm", u"Ng\u01b0\u1eddi nh\u1eadp", None))
        ___qtablewidgetitem7 = self.recordsTable.horizontalHeaderItem(8)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("GradesForm", u"Tr\u1ea1ng th\u00e1i", None))
        ___qtablewidgetitem8 = self.recordsTable.horizontalHeaderItem(9)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("GradesForm", u"Thao t\u00e1c", None))
        self.countLabel.setText(QCoreApplication.translate("GradesForm", u"Kh\u00f4ng c\u00f3 d\u1eef li\u1ec7u", None))
    # retranslateUi

