# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'register.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_RegisterForm(object):
    def setupUi(self, RegisterForm):
        if not RegisterForm.objectName():
            RegisterForm.setObjectName(u"RegisterForm")
        RegisterForm.resize(460, 302)
        self.mainLayout = QVBoxLayout(RegisterForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(RegisterForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(RegisterForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.label0 = QLabel(RegisterForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QLineEdit(RegisterForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(RegisterForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QLineEdit(RegisterForm)
        self.input1.setObjectName(u"input1")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)

        self.label2 = QLabel(RegisterForm)
        self.label2.setObjectName(u"label2")

        self.fields.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label2)

        self.input2 = QLineEdit(RegisterForm)
        self.input2.setObjectName(u"input2")
        self.input2.setEchoMode(QLineEdit.Password)

        self.fields.setWidget(2, QFormLayout.ItemRole.FieldRole, self.input2)

        self.label3 = QLabel(RegisterForm)
        self.label3.setObjectName(u"label3")

        self.fields.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label3)

        self.input3 = QLineEdit(RegisterForm)
        self.input3.setObjectName(u"input3")
        self.input3.setEchoMode(QLineEdit.Password)

        self.fields.setWidget(3, QFormLayout.ItemRole.FieldRole, self.input3)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(RegisterForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.submitButton = QPushButton(RegisterForm)
        self.submitButton.setObjectName(u"submitButton")

        self.mainLayout.addWidget(self.submitButton)


        self.retranslateUi(RegisterForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(RegisterForm)
    # setupUi

    def retranslateUi(self, RegisterForm):
        RegisterForm.setWindowTitle(QCoreApplication.translate("RegisterForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
        self.heading.setText(QCoreApplication.translate("RegisterForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
        self.hintLabel.setText(QCoreApplication.translate("RegisterForm", u"D\u00f9ng m\u1eadt kh\u1ea9u th\u1eed nghi\u1ec7m t\u1eeb 6 k\u00fd t\u1ef1.", None))
        self.label0.setText(QCoreApplication.translate("RegisterForm", u"T\u00ean \u0111\u0103ng nh\u1eadp", None))
        self.label1.setText(QCoreApplication.translate("RegisterForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        self.label2.setText(QCoreApplication.translate("RegisterForm", u"M\u1eadt kh\u1ea9u", None))
        self.label3.setText(QCoreApplication.translate("RegisterForm", u"Nh\u1eadp l\u1ea1i m\u1eadt kh\u1ea9u", None))
        self.errorLabel.setText("")
        self.errorLabel.setStyleSheet(QCoreApplication.translate("RegisterForm", u"color:#c32b38", None))
        self.submitButton.setText(QCoreApplication.translate("RegisterForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
    # retranslateUi

