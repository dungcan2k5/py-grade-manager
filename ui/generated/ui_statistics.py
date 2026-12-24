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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QProgressBar, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_StatisticsForm(object):
    def setupUi(self, StatisticsForm):
        if not StatisticsForm.objectName():
            StatisticsForm.setObjectName(u"StatisticsForm")
        StatisticsForm.resize(1120, 670)
        self.mainLayout = QVBoxLayout(StatisticsForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(StatisticsForm)
        self.heading.setObjectName(u"heading")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.heading.setFont(font)

        self.mainLayout.addWidget(self.heading)

        self.filters = QHBoxLayout()
        self.filters.setObjectName(u"filters")
        self.sessionLabel = QLabel(StatisticsForm)
        self.sessionLabel.setObjectName(u"sessionLabel")

        self.filters.addWidget(self.sessionLabel)

        self.sessionCombo = QComboBox(StatisticsForm)
        self.sessionCombo.setObjectName(u"sessionCombo")

        self.filters.addWidget(self.sessionCombo)

        self.filters.setStretch(1, 1)

        self.mainLayout.addLayout(self.filters)

        self.actions = QHBoxLayout()
        self.actions.setObjectName(u"actions")
        self.actionSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.actions.addItem(self.actionSpace)

        self.pdfButton = QPushButton(StatisticsForm)
        self.pdfButton.setObjectName(u"pdfButton")

        self.actions.addWidget(self.pdfButton)

        self.excelButton = QPushButton(StatisticsForm)
        self.excelButton.setObjectName(u"excelButton")

        self.actions.addWidget(self.excelButton)


        self.mainLayout.addLayout(self.actions)

        self.chartTitle = QLabel(StatisticsForm)
        self.chartTitle.setObjectName(u"chartTitle")

        self.mainLayout.addWidget(self.chartTitle)

        self.summary = QLabel(StatisticsForm)
        self.summary.setObjectName(u"summary")

        self.mainLayout.addWidget(self.summary)

        self.rangeLabel0 = QLabel(StatisticsForm)
        self.rangeLabel0.setObjectName(u"rangeLabel0")

        self.mainLayout.addWidget(self.rangeLabel0)

        self.bar0 = QProgressBar(StatisticsForm)
        self.bar0.setObjectName(u"bar0")
        self.bar0.setTextVisible(False)
        self.bar0.setValue(0)

        self.mainLayout.addWidget(self.bar0)

        self.rangeLabel1 = QLabel(StatisticsForm)
        self.rangeLabel1.setObjectName(u"rangeLabel1")

        self.mainLayout.addWidget(self.rangeLabel1)

        self.bar1 = QProgressBar(StatisticsForm)
        self.bar1.setObjectName(u"bar1")
        self.bar1.setTextVisible(False)
        self.bar1.setValue(0)

        self.mainLayout.addWidget(self.bar1)

        self.rangeLabel2 = QLabel(StatisticsForm)
        self.rangeLabel2.setObjectName(u"rangeLabel2")

        self.mainLayout.addWidget(self.rangeLabel2)

        self.bar2 = QProgressBar(StatisticsForm)
        self.bar2.setObjectName(u"bar2")
        self.bar2.setTextVisible(False)
        self.bar2.setValue(0)

        self.mainLayout.addWidget(self.bar2)

        self.rangeLabel3 = QLabel(StatisticsForm)
        self.rangeLabel3.setObjectName(u"rangeLabel3")

        self.mainLayout.addWidget(self.rangeLabel3)

        self.bar3 = QProgressBar(StatisticsForm)
        self.bar3.setObjectName(u"bar3")
        self.bar3.setTextVisible(False)
        self.bar3.setValue(0)

        self.mainLayout.addWidget(self.bar3)

        self.chartSpace = QSpacerItem(15, 15, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.mainLayout.addItem(self.chartSpace)


        self.retranslateUi(StatisticsForm)

        QMetaObject.connectSlotsByName(StatisticsForm)
    # setupUi

    def retranslateUi(self, StatisticsForm):
        StatisticsForm.setWindowTitle(QCoreApplication.translate("StatisticsForm", u"Th\u1ed1ng k\u00ea & B\u00e1o c\u00e1o", None))
        self.heading.setText(QCoreApplication.translate("StatisticsForm", u"Th\u1ed1ng k\u00ea & B\u00e1o c\u00e1o", None))
        self.sessionLabel.setText(QCoreApplication.translate("StatisticsForm", u"Ca thi", None))
        self.pdfButton.setText(QCoreApplication.translate("StatisticsForm", u"Xu\u1ea5t PDF", None))
        self.excelButton.setText(QCoreApplication.translate("StatisticsForm", u"Xu\u1ea5t Excel", None))
        self.chartTitle.setText(QCoreApplication.translate("StatisticsForm", u"Ph\u00e2n b\u1ed1 \u0111i\u1ec3m thi", None))
        self.summary.setText(QCoreApplication.translate("StatisticsForm", u"Ch\u01b0a c\u00f3 \u0111i\u1ec3m cho ca thi n\u00e0y.", None))
        self.rangeLabel0.setText(QCoreApplication.translate("StatisticsForm", u"D\u01b0\u1edbi 5", None))
        self.rangeLabel1.setText(QCoreApplication.translate("StatisticsForm", u"5 \u0111\u1ebfn d\u01b0\u1edbi 6,5", None))
        self.rangeLabel2.setText(QCoreApplication.translate("StatisticsForm", u"6,5 \u0111\u1ebfn d\u01b0\u1edbi 8", None))
        self.rangeLabel3.setText(QCoreApplication.translate("StatisticsForm", u"8 \u0111\u1ebfn 10", None))
    # retranslateUi

