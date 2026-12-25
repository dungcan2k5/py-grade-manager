# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'student.ui'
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
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_StudentForm(object):
    def setupUi(self, StudentForm):
        if not StudentForm.objectName():
            StudentForm.setObjectName(u"StudentForm")
        StudentForm.resize(460, 245)
        self.mainLayout = QVBoxLayout(StudentForm)
        self.mainLayout.setSpacing(14)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(24, 20, 24, 20)
        self.heading = QLabel(StudentForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(StudentForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.fields.setHorizontalSpacing(14)
        self.label0 = QLabel(StudentForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QLineEdit(StudentForm)
        self.input0.setObjectName(u"input0")
        self.input0.setMaxLength(8)

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(StudentForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QLineEdit(StudentForm)
        self.input1.setObjectName(u"input1")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(StudentForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.buttonRow = QHBoxLayout()
        self.buttonRow.setObjectName(u"buttonRow")
        self.btnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonRow.addItem(self.btnSpacer)

        self.cancelButton = QPushButton(StudentForm)
        self.cancelButton.setObjectName(u"cancelButton")

        self.buttonRow.addWidget(self.cancelButton)

        self.submitButton = QPushButton(StudentForm)
        self.submitButton.setObjectName(u"submitButton")

        self.buttonRow.addWidget(self.submitButton)


        self.mainLayout.addLayout(self.buttonRow)


        self.retranslateUi(StudentForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(StudentForm)
    # setupUi

    def retranslateUi(self, StudentForm):
        StudentForm.setWindowTitle(QCoreApplication.translate("StudentForm", u"Th\u00eam sinh vi\u00ean", None))
        self.heading.setText(QCoreApplication.translate("StudentForm", u"Th\u00eam sinh vi\u00ean", None))
        self.hintLabel.setText(QCoreApplication.translate("StudentForm", u"M\u00e3 sinh vi\u00ean t\u1ed1i \u0111a 8 k\u00fd t\u1ef1 (VD: A47216).", None))
        self.label0.setText(QCoreApplication.translate("StudentForm", u"M\u00e3 SV", None))
        self.input0.setPlaceholderText(QCoreApplication.translate("StudentForm", u"VD: A47216", None))
        self.label1.setText(QCoreApplication.translate("StudentForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        self.input1.setPlaceholderText(QCoreApplication.translate("StudentForm", u"VD: Nguy\u1ec5n V\u0103n Minh", None))
        self.errorLabel.setText("")
        self.cancelButton.setText(QCoreApplication.translate("StudentForm", u"H\u1ee7y", None))
        self.submitButton.setText(QCoreApplication.translate("StudentForm", u"Th\u00eam sinh vi\u00ean", None))
        self.submitButton.setProperty(u"variant", QCoreApplication.translate("StudentForm", u"primary", None))
    # retranslateUi

