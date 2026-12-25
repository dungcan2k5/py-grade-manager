# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'row_actions.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QPushButton, QSizePolicy,
    QSpacerItem, QWidget)

class Ui_RowActions(object):
    def setupUi(self, RowActions):
        if not RowActions.objectName():
            RowActions.setObjectName(u"RowActions")
        self.buttons = QHBoxLayout(RowActions)
        self.buttons.setSpacing(6)
        self.buttons.setObjectName(u"buttons")
        self.buttons.setContentsMargins(6, 4, 6, 4)
        self.leftSp = QSpacerItem(2, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttons.addItem(self.leftSp)

        self.editButton = QPushButton(RowActions)
        self.editButton.setObjectName(u"editButton")
        self.editButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.buttons.addWidget(self.editButton)

        self.deleteButton = QPushButton(RowActions)
        self.deleteButton.setObjectName(u"deleteButton")
        self.deleteButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.buttons.addWidget(self.deleteButton)

        self.rightSp = QSpacerItem(2, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttons.addItem(self.rightSp)


        self.retranslateUi(RowActions)

        QMetaObject.connectSlotsByName(RowActions)
    # setupUi

    def retranslateUi(self, RowActions):
#if QT_CONFIG(tooltip)
        self.editButton.setToolTip(QCoreApplication.translate("RowActions", u"S\u1eeda", None))
#endif // QT_CONFIG(tooltip)
        self.editButton.setText("")
        self.editButton.setProperty(u"variant", QCoreApplication.translate("RowActions", u"icon-edit", None))
#if QT_CONFIG(tooltip)
        self.deleteButton.setToolTip(QCoreApplication.translate("RowActions", u"X\u00f3a", None))
#endif // QT_CONFIG(tooltip)
        self.deleteButton.setText("")
        self.deleteButton.setProperty(u"variant", QCoreApplication.translate("RowActions", u"icon-delete", None))
        pass
    # retranslateUi

