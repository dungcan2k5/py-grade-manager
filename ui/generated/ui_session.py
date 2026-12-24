# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'session.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFormLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_SessionForm(object):
    def setupUi(self, SessionForm):
        if not SessionForm.objectName():
            SessionForm.setObjectName(u"SessionForm")
        SessionForm.resize(460, 335)
        self.mainLayout = QVBoxLayout(SessionForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(SessionForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(SessionForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.label0 = QLabel(SessionForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QLineEdit(SessionForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(SessionForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QComboBox(SessionForm)
        self.input1.setObjectName(u"input1")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)

        self.label2 = QLabel(SessionForm)
        self.label2.setObjectName(u"label2")

        self.fields.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label2)

        self.input2 = QLineEdit(SessionForm)
        self.input2.setObjectName(u"input2")

        self.fields.setWidget(2, QFormLayout.ItemRole.FieldRole, self.input2)

        self.label3 = QLabel(SessionForm)
        self.label3.setObjectName(u"label3")

        self.fields.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label3)

        self.input3 = QLineEdit(SessionForm)
        self.input3.setObjectName(u"input3")

        self.fields.setWidget(3, QFormLayout.ItemRole.FieldRole, self.input3)

        self.label4 = QLabel(SessionForm)
        self.label4.setObjectName(u"label4")

        self.fields.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label4)

        self.input4 = QLineEdit(SessionForm)
        self.input4.setObjectName(u"input4")

        self.fields.setWidget(4, QFormLayout.ItemRole.FieldRole, self.input4)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(SessionForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.submitButton = QPushButton(SessionForm)
        self.submitButton.setObjectName(u"submitButton")

        self.mainLayout.addWidget(self.submitButton)


        self.retranslateUi(SessionForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(SessionForm)
    # setupUi

    def retranslateUi(self, SessionForm):
        SessionForm.setWindowTitle(QCoreApplication.translate("SessionForm", u"Th\u00eam ca thi", None))
        self.heading.setText(QCoreApplication.translate("SessionForm", u"Th\u00eam ca thi", None))
        self.hintLabel.setText(QCoreApplication.translate("SessionForm", u"Ng\u00e0y gi\u1edd theo m\u1eabu 22/12/2026 08:00", None))
        self.label0.setText(QCoreApplication.translate("SessionForm", u"M\u00e3 ca", None))
        self.label1.setText(QCoreApplication.translate("SessionForm", u"M\u00f4n thi", None))
        self.label2.setText(QCoreApplication.translate("SessionForm", u"Ca thi", None))
        self.label3.setText(QCoreApplication.translate("SessionForm", u"Ph\u00f2ng", None))
        self.label4.setText(QCoreApplication.translate("SessionForm", u"Ng\u00e0y gi\u1edd", None))
        self.errorLabel.setText("")
        self.errorLabel.setStyleSheet(QCoreApplication.translate("SessionForm", u"color:#c32b38", None))
        self.submitButton.setText(QCoreApplication.translate("SessionForm", u"Th\u00eam ca thi", None))
    # retranslateUi

