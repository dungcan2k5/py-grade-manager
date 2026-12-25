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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_LoginForm(object):
    def setupUi(self, LoginForm):
        if not LoginForm.objectName():
            LoginForm.setObjectName(u"LoginForm")
        LoginForm.resize(460, 310)
        self.mainLayout = QVBoxLayout(LoginForm)
        self.mainLayout.setSpacing(14)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(28, 24, 28, 24)
        self.brandRow = QHBoxLayout()
        self.brandRow.setSpacing(10)
        self.brandRow.setObjectName(u"brandRow")
        self.brandLogo = QLabel(LoginForm)
        self.brandLogo.setObjectName(u"brandLogo")
        self.brandLogo.setMinimumSize(QSize(36, 36))
        self.brandLogo.setMaximumSize(QSize(36, 36))

        self.brandRow.addWidget(self.brandLogo)

        self.heading = QLabel(LoginForm)
        self.heading.setObjectName(u"heading")

        self.brandRow.addWidget(self.heading)


        self.mainLayout.addLayout(self.brandRow)

        self.hintLabel = QLabel(LoginForm)
        self.hintLabel.setObjectName(u"hintLabel")
        self.hintLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.fields.setHorizontalSpacing(14)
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
        self.submitButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.mainLayout.addWidget(self.submitButton)

        self.registerButton = QPushButton(LoginForm)
        self.registerButton.setObjectName(u"registerButton")
        self.registerButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.mainLayout.addWidget(self.registerButton)


        self.retranslateUi(LoginForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(LoginForm)
    # setupUi

    def retranslateUi(self, LoginForm):
        LoginForm.setWindowTitle(QCoreApplication.translate("LoginForm", u"EMS - \u0110\u0103ng nh\u1eadp h\u1ec7 th\u1ed1ng", None))
        self.heading.setText(QCoreApplication.translate("LoginForm", u"EMS - \u0110\u0103ng nh\u1eadp", None))
        self.hintLabel.setText(QCoreApplication.translate("LoginForm", u"\u0110\u0103ng nh\u1eadp b\u1eb1ng t\u00e0i kho\u1ea3n h\u1ec7 th\u1ed1ng ho\u1eb7c \u0111\u0103ng k\u00fd t\u00e0i kho\u1ea3n Gi\u1ea3ng vi\u00ean m\u1edbi.", None))
        self.label0.setText(QCoreApplication.translate("LoginForm", u"T\u00ean \u0111\u0103ng nh\u1eadp", None))
        self.input0.setPlaceholderText(QCoreApplication.translate("LoginForm", u"Nh\u1eadp t\u00ean \u0111\u0103ng nh\u1eadp", None))
        self.label1.setText(QCoreApplication.translate("LoginForm", u"M\u1eadt kh\u1ea9u", None))
        self.input1.setPlaceholderText(QCoreApplication.translate("LoginForm", u"Nh\u1eadp m\u1eadt kh\u1ea9u", None))
        self.errorLabel.setText("")
        self.submitButton.setText(QCoreApplication.translate("LoginForm", u"\u0110\u0103ng nh\u1eadp", None))
        self.submitButton.setProperty(u"variant", QCoreApplication.translate("LoginForm", u"primary", None))
        self.registerButton.setText(QCoreApplication.translate("LoginForm", u"T\u1ea1o t\u00e0i kho\u1ea3n Gi\u1ea3ng vi\u00ean m\u1edbi", None))
    # retranslateUi

