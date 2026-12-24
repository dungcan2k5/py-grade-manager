# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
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

class Ui_LoginForm(object):
    def setupUi(self, LoginForm):
        if not LoginForm.objectName():
            LoginForm.setObjectName(u"LoginForm")
        LoginForm.resize(460, 236)
        self.mainLayout = QVBoxLayout(LoginForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(LoginForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(LoginForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.label0 = QLabel(LoginForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QLineEdit(LoginForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(LoginForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QLineEdit(LoginForm)
        self.input1.setObjectName(u"input1")
        self.input1.setEchoMode(QLineEdit.Password)

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(LoginForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.submitButton = QPushButton(LoginForm)
        self.submitButton.setObjectName(u"submitButton")

        self.mainLayout.addWidget(self.submitButton)

        self.registerButton = QPushButton(LoginForm)
        self.registerButton.setObjectName(u"registerButton")

        self.mainLayout.addWidget(self.registerButton)


        self.retranslateUi(LoginForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(LoginForm)
    # setupUi

    def retranslateUi(self, LoginForm):
        LoginForm.setWindowTitle(QCoreApplication.translate("LoginForm", u"\u0110\u0103ng nh\u1eadp", None))
        self.heading.setText(QCoreApplication.translate("LoginForm", u"\u0110\u0103ng nh\u1eadp", None))
        self.hintLabel.setText(QCoreApplication.translate("LoginForm", u"Qu\u1ea3n l\u00fd \u0111i\u1ec3m thi   \u2022   D\u00f9ng th\u1eed admin / admin123", None))
        self.label0.setText(QCoreApplication.translate("LoginForm", u"T\u00ean \u0111\u0103ng nh\u1eadp", None))
        self.label1.setText(QCoreApplication.translate("LoginForm", u"M\u1eadt kh\u1ea9u", None))
        self.errorLabel.setText("")
        self.errorLabel.setStyleSheet(QCoreApplication.translate("LoginForm", u"color:#c32b38", None))
        self.submitButton.setText(QCoreApplication.translate("LoginForm", u"\u0110\u0103ng nh\u1eadp", None))
        self.registerButton.setText(QCoreApplication.translate("LoginForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
    # retranslateUi

