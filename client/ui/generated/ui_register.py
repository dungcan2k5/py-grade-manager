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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFormLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_RegisterForm(object):
    def setupUi(self, RegisterForm):
        if not RegisterForm.objectName():
            RegisterForm.setObjectName(u"RegisterForm")
        RegisterForm.resize(470, 360)
        self.mainLayout = QVBoxLayout(RegisterForm)
        self.mainLayout.setSpacing(14)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(24, 20, 24, 20)
        self.heading = QLabel(RegisterForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(RegisterForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.fields.setHorizontalSpacing(14)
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

        self.label4 = QLabel(RegisterForm)
        self.label4.setObjectName(u"label4")

        self.fields.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label4)

        self.input4 = QComboBox(RegisterForm)
        self.input4.setObjectName(u"input4")

        self.fields.setWidget(4, QFormLayout.ItemRole.FieldRole, self.input4)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(RegisterForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.buttonRow = QHBoxLayout()
        self.buttonRow.setObjectName(u"buttonRow")
        self.btnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonRow.addItem(self.btnSpacer)

        self.cancelButton = QPushButton(RegisterForm)
        self.cancelButton.setObjectName(u"cancelButton")

        self.buttonRow.addWidget(self.cancelButton)

        self.submitButton = QPushButton(RegisterForm)
        self.submitButton.setObjectName(u"submitButton")

        self.buttonRow.addWidget(self.submitButton)


        self.mainLayout.addLayout(self.buttonRow)


        self.retranslateUi(RegisterForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(RegisterForm)
    # setupUi

    def retranslateUi(self, RegisterForm):
        RegisterForm.setWindowTitle(QCoreApplication.translate("RegisterForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
        self.heading.setText(QCoreApplication.translate("RegisterForm", u"T\u1ea1o t\u00e0i kho\u1ea3n m\u1edbi", None))
        self.hintLabel.setText(QCoreApplication.translate("RegisterForm", u"M\u1eadt kh\u1ea9u c\u1ea7n t\u1ed1i thi\u1ec3u 6 k\u00fd t\u1ef1.", None))
        self.label0.setText(QCoreApplication.translate("RegisterForm", u"T\u00ean \u0111\u0103ng nh\u1eadp", None))
        self.input0.setPlaceholderText(QCoreApplication.translate("RegisterForm", u"VD: gv_nguyena", None))
        self.label1.setText(QCoreApplication.translate("RegisterForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        self.input1.setPlaceholderText(QCoreApplication.translate("RegisterForm", u"VD: Nguy\u1ec5n V\u0103n A", None))
        self.label2.setText(QCoreApplication.translate("RegisterForm", u"M\u1eadt kh\u1ea9u", None))
        self.label3.setText(QCoreApplication.translate("RegisterForm", u"Nh\u1eadp l\u1ea1i m\u1eadt kh\u1ea9u", None))
        self.label4.setText(QCoreApplication.translate("RegisterForm", u"Vai tr\u00f2", None))
        self.errorLabel.setText("")
        self.cancelButton.setText(QCoreApplication.translate("RegisterForm", u"H\u1ee7y", None))
        self.submitButton.setText(QCoreApplication.translate("RegisterForm", u"T\u1ea1o t\u00e0i kho\u1ea3n", None))
        self.submitButton.setProperty(u"variant", QCoreApplication.translate("RegisterForm", u"primary", None))
    # retranslateUi

