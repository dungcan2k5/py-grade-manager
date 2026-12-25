# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'row_check.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QHBoxLayout, QSizePolicy,
    QWidget)

class Ui_RowCheck(object):
    def setupUi(self, RowCheck):
        if not RowCheck.objectName():
            RowCheck.setObjectName(u"RowCheck")
        self.checkLayout = QHBoxLayout(RowCheck)
        self.checkLayout.setObjectName(u"checkLayout")
        self.checkLayout.setContentsMargins(0, 0, 0, 0)
        self.checkBox = QCheckBox(RowCheck)
        self.checkBox.setObjectName(u"checkBox")

        self.checkLayout.addWidget(self.checkBox, 0, Qt.AlignHCenter|Qt.AlignVCenter)


        self.retranslateUi(RowCheck)

        QMetaObject.connectSlotsByName(RowCheck)
    # setupUi

    def retranslateUi(self, RowCheck):
#if QT_CONFIG(accessibility)
        self.checkBox.setAccessibleName(QCoreApplication.translate("RowCheck", u"Ch\u1ecdn d\u00f2ng", None))
#endif // QT_CONFIG(accessibility)
        pass
    # retranslateUi

