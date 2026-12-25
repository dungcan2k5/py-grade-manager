# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'statistics.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_StatisticsForm(object):
    def setupUi(self, StatisticsForm):
        if not StatisticsForm.objectName():
            StatisticsForm.setObjectName(u"StatisticsForm")
        StatisticsForm.resize(1040, 640)
        self.outerLayout = QVBoxLayout(StatisticsForm)
        self.outerLayout.setSpacing(14)
        self.outerLayout.setObjectName(u"outerLayout")
        self.outerLayout.setContentsMargins(0, 0, 0, 0)
        self.filterCard = QFrame(StatisticsForm)
        self.filterCard.setObjectName(u"filterCard")
        self.filterLayout = QHBoxLayout(self.filterCard)
        self.filterLayout.setSpacing(12)
        self.filterLayout.setObjectName(u"filterLayout")
        self.filterLayout.setContentsMargins(18, 14, 18, 14)
        self.subjectLabel = QLabel(self.filterCard)
        self.subjectLabel.setObjectName(u"subjectLabel")

        self.filterLayout.addWidget(self.subjectLabel)

        self.subjectCombo = QComboBox(self.filterCard)
        self.subjectCombo.setObjectName(u"subjectCombo")

        self.filterLayout.addWidget(self.subjectCombo)

        self.pdfButton = QPushButton(self.filterCard)
        self.pdfButton.setObjectName(u"pdfButton")
        self.pdfButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.filterLayout.addWidget(self.pdfButton)

        self.excelButton = QPushButton(self.filterCard)
        self.excelButton.setObjectName(u"excelButton")
        self.excelButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.filterLayout.addWidget(self.excelButton)

        self.filterLayout.setStretch(1, 1)

        self.outerLayout.addWidget(self.filterCard)

        self.kpiRow = QHBoxLayout()
        self.kpiRow.setSpacing(14)
        self.kpiRow.setObjectName(u"kpiRow")
        self.kpiTotalCard = QFrame(StatisticsForm)
        self.kpiTotalCard.setObjectName(u"kpiTotalCard")
        self.kpiTotalLayout = QVBoxLayout(self.kpiTotalCard)
        self.kpiTotalLayout.setSpacing(4)
        self.kpiTotalLayout.setObjectName(u"kpiTotalLayout")
        self.kpiTotalTitle = QLabel(self.kpiTotalCard)
        self.kpiTotalTitle.setObjectName(u"kpiTotalTitle")

        self.kpiTotalLayout.addWidget(self.kpiTotalTitle)

        self.kpiTotalValue = QLabel(self.kpiTotalCard)
        self.kpiTotalValue.setObjectName(u"kpiTotalValue")

        self.kpiTotalLayout.addWidget(self.kpiTotalValue)

        self.kpiTotalSub = QLabel(self.kpiTotalCard)
        self.kpiTotalSub.setObjectName(u"kpiTotalSub")

        self.kpiTotalLayout.addWidget(self.kpiTotalSub)


        self.kpiRow.addWidget(self.kpiTotalCard)

        self.kpiAvgCard = QFrame(StatisticsForm)
        self.kpiAvgCard.setObjectName(u"kpiAvgCard")
        self.kpiAvgLayout = QVBoxLayout(self.kpiAvgCard)
        self.kpiAvgLayout.setSpacing(4)
        self.kpiAvgLayout.setObjectName(u"kpiAvgLayout")
        self.kpiAvgTitle = QLabel(self.kpiAvgCard)
        self.kpiAvgTitle.setObjectName(u"kpiAvgTitle")

        self.kpiAvgLayout.addWidget(self.kpiAvgTitle)

        self.kpiAvgValue = QLabel(self.kpiAvgCard)
        self.kpiAvgValue.setObjectName(u"kpiAvgValue")

        self.kpiAvgLayout.addWidget(self.kpiAvgValue)

        self.kpiAvgSub = QLabel(self.kpiAvgCard)
        self.kpiAvgSub.setObjectName(u"kpiAvgSub")

        self.kpiAvgLayout.addWidget(self.kpiAvgSub)


        self.kpiRow.addWidget(self.kpiAvgCard)

        self.kpiPassCard = QFrame(StatisticsForm)
        self.kpiPassCard.setObjectName(u"kpiPassCard")
        self.kpiPassLayout = QVBoxLayout(self.kpiPassCard)
        self.kpiPassLayout.setSpacing(4)
        self.kpiPassLayout.setObjectName(u"kpiPassLayout")
        self.kpiPassTitle = QLabel(self.kpiPassCard)
        self.kpiPassTitle.setObjectName(u"kpiPassTitle")

        self.kpiPassLayout.addWidget(self.kpiPassTitle)

        self.kpiPassValue = QLabel(self.kpiPassCard)
        self.kpiPassValue.setObjectName(u"kpiPassValue")

        self.kpiPassLayout.addWidget(self.kpiPassValue)

        self.kpiPassSub = QLabel(self.kpiPassCard)
        self.kpiPassSub.setObjectName(u"kpiPassSub")

        self.kpiPassLayout.addWidget(self.kpiPassSub)


        self.kpiRow.addWidget(self.kpiPassCard)

        self.kpiBannedCard = QFrame(StatisticsForm)
        self.kpiBannedCard.setObjectName(u"kpiBannedCard")
        self.kpiBannedLayout = QVBoxLayout(self.kpiBannedCard)
        self.kpiBannedLayout.setSpacing(4)
        self.kpiBannedLayout.setObjectName(u"kpiBannedLayout")
        self.kpiBannedTitle = QLabel(self.kpiBannedCard)
        self.kpiBannedTitle.setObjectName(u"kpiBannedTitle")

        self.kpiBannedLayout.addWidget(self.kpiBannedTitle)

        self.kpiBannedValue = QLabel(self.kpiBannedCard)
        self.kpiBannedValue.setObjectName(u"kpiBannedValue")

        self.kpiBannedLayout.addWidget(self.kpiBannedValue)

        self.kpiBannedSub = QLabel(self.kpiBannedCard)
        self.kpiBannedSub.setObjectName(u"kpiBannedSub")

        self.kpiBannedLayout.addWidget(self.kpiBannedSub)


        self.kpiRow.addWidget(self.kpiBannedCard)


        self.outerLayout.addLayout(self.kpiRow)

        self.bodyRow = QHBoxLayout()
        self.bodyRow.setSpacing(14)
        self.bodyRow.setObjectName(u"bodyRow")
        self.chartCard = QFrame(StatisticsForm)
        self.chartCard.setObjectName(u"chartCard")
        self.chartCardLayout = QVBoxLayout(self.chartCard)
        self.chartCardLayout.setSpacing(8)
        self.chartCardLayout.setObjectName(u"chartCardLayout")
        self.chartCardLayout.setContentsMargins(16, 14, 16, 14)
        self.chartTitle = QLabel(self.chartCard)
        self.chartTitle.setObjectName(u"chartTitle")
        font = QFont()
        font.setPointSize(11)
        font.setBold(True)
        self.chartTitle.setFont(font)

        self.chartCardLayout.addWidget(self.chartTitle)

        self.chartContainer = QWidget(self.chartCard)
        self.chartContainer.setObjectName(u"chartContainer")
        self.chartContainer.setMinimumSize(QSize(420, 300))
        self.chartLayout = QVBoxLayout(self.chartContainer)
        self.chartLayout.setObjectName(u"chartLayout")
        self.chartLayout.setContentsMargins(0, 0, 0, 0)

        self.chartCardLayout.addWidget(self.chartContainer)


        self.bodyRow.addWidget(self.chartCard)

        self.tableCard = QFrame(StatisticsForm)
        self.tableCard.setObjectName(u"tableCard")
        self.tableCardLayout = QVBoxLayout(self.tableCard)
        self.tableCardLayout.setSpacing(8)
        self.tableCardLayout.setObjectName(u"tableCardLayout")
        self.tableCardLayout.setContentsMargins(16, 14, 16, 14)
        self.tableTitle = QLabel(self.tableCard)
        self.tableTitle.setObjectName(u"tableTitle")
        self.tableTitle.setFont(font)

        self.tableCardLayout.addWidget(self.tableTitle)

        self.summaryTable = QTableWidget(self.tableCard)
        if (self.summaryTable.columnCount() < 4):
            self.summaryTable.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.summaryTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.summaryTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.summaryTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.summaryTable.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.summaryTable.setObjectName(u"summaryTable")
        self.summaryTable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.summaryTable.setSelectionMode(QAbstractItemView.NoSelection)
        self.summaryTable.setShowGrid(False)
        self.summaryTable.verticalHeader().setVisible(False)
        self.summaryTable.verticalHeader().setDefaultSectionSize(40)

        self.tableCardLayout.addWidget(self.summaryTable)


        self.bodyRow.addWidget(self.tableCard)

        self.bodyRow.setStretch(0, 3)
        self.bodyRow.setStretch(1, 2)

        self.outerLayout.addLayout(self.bodyRow)


        self.retranslateUi(StatisticsForm)

        QMetaObject.connectSlotsByName(StatisticsForm)
    # setupUi

    def retranslateUi(self, StatisticsForm):
        StatisticsForm.setWindowTitle(QCoreApplication.translate("StatisticsForm", u"Th\u1ed1ng k\u00ea & B\u00e1o c\u00e1o", None))
        self.filterCard.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"card", None))
        self.subjectLabel.setText(QCoreApplication.translate("StatisticsForm", u"Ch\u1ecdn m\u00f4n h\u1ecdc:", None))
        self.subjectLabel.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"fieldLabel", None))
        self.pdfButton.setText(QCoreApplication.translate("StatisticsForm", u"Xu\u1ea5t b\u00e1o c\u00e1o PDF", None))
        self.pdfButton.setProperty(u"variant", QCoreApplication.translate("StatisticsForm", u"outline-pdf", None))
        self.excelButton.setText(QCoreApplication.translate("StatisticsForm", u"Xu\u1ea5t b\u00e1o c\u00e1o Excel", None))
        self.excelButton.setProperty(u"variant", QCoreApplication.translate("StatisticsForm", u"outline-excel", None))
        self.kpiTotalCard.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiCard", None))
        self.kpiTotalTitle.setText(QCoreApplication.translate("StatisticsForm", u"T\u1ed4NG S\u1ed0 SINH VI\u00caN", None))
        self.kpiTotalTitle.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiTitle", None))
        self.kpiTotalValue.setText(QCoreApplication.translate("StatisticsForm", u"0", None))
        self.kpiTotalValue.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiValueBlue", None))
        self.kpiTotalSub.setText(QCoreApplication.translate("StatisticsForm", u"T\u1ed5ng SV h\u1ec7 th\u1ed1ng: 0", None))
        self.kpiTotalSub.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiSub", None))
        self.kpiAvgCard.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiCard", None))
        self.kpiAvgTitle.setText(QCoreApplication.translate("StatisticsForm", u"\u0110I\u1ec2M TRUNG B\u00ccNH", None))
        self.kpiAvgTitle.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiTitle", None))
        self.kpiAvgValue.setText(QCoreApplication.translate("StatisticsForm", u"--", None))
        self.kpiAvgValue.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiValue", None))
        self.kpiAvgSub.setText(QCoreApplication.translate("StatisticsForm", u"Cao nh\u1ea5t: --  \u2022  Th\u1ea5p nh\u1ea5t: --", None))
        self.kpiAvgSub.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiSub", None))
        self.kpiPassCard.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiCard", None))
        self.kpiPassTitle.setText(QCoreApplication.translate("StatisticsForm", u"\u0110\u1ea0T (\u2265 5.0 \u0110I\u1ec2M)", None))
        self.kpiPassTitle.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiTitle", None))
        self.kpiPassValue.setText(QCoreApplication.translate("StatisticsForm", u"0%", None))
        self.kpiPassValue.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiValueGreen", None))
        self.kpiPassSub.setText(QCoreApplication.translate("StatisticsForm", u"0 sinh vi\u00ean \u0111\u1ea1t", None))
        self.kpiPassSub.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiSub", None))
        self.kpiBannedCard.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiCardRed", None))
        self.kpiBannedTitle.setText(QCoreApplication.translate("StatisticsForm", u"SINH VI\u00caN B\u1eca C\u1ea4M THI", None))
        self.kpiBannedTitle.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiTitle", None))
        self.kpiBannedValue.setText(QCoreApplication.translate("StatisticsForm", u"0", None))
        self.kpiBannedValue.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiValueRed", None))
        self.kpiBannedSub.setText(QCoreApplication.translate("StatisticsForm", u"Chi\u1ebfm 0.0%", None))
        self.kpiBannedSub.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"kpiSub", None))
        self.chartCard.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"card", None))
        self.chartTitle.setText(QCoreApplication.translate("StatisticsForm", u"Bi\u1ec3u \u0111\u1ed3 ph\u00e2n ph\u1ed1i \u0111i\u1ec3m thi", None))
        self.tableCard.setProperty(u"class", QCoreApplication.translate("StatisticsForm", u"card", None))
        self.tableTitle.setText(QCoreApplication.translate("StatisticsForm", u"B\u1ea3ng t\u1ed5ng h\u1ee3p ph\u00e2n ph\u1ed1i \u0111i\u1ec3m", None))
        ___qtablewidgetitem = self.summaryTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("StatisticsForm", u"M\u1ee9c \u0111i\u1ec3m", None))
        ___qtablewidgetitem1 = self.summaryTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("StatisticsForm", u"X\u1ebfp lo\u1ea1i", None))
        ___qtablewidgetitem2 = self.summaryTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("StatisticsForm", u"S\u1ed1 l\u01b0\u1ee3ng", None))
        ___qtablewidgetitem3 = self.summaryTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("StatisticsForm", u"T\u1ef7 l\u1ec7 (%)", None))
    # retranslateUi

