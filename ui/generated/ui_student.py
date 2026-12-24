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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_StudentForm(object):
    def setupUi(self, StudentForm):
        if not StudentForm.objectName():
            StudentForm.setObjectName(u"StudentForm")
        StudentForm.resize(460, 269)
        self.mainLayout = QVBoxLayout(StudentForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(StudentForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(StudentForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.label0 = QLabel(StudentForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QLineEdit(StudentForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(StudentForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QLineEdit(StudentForm)
        self.input1.setObjectName(u"input1")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)

        self.label2 = QLabel(StudentForm)
        self.label2.setObjectName(u"label2")

        self.fields.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label2)

        self.input2 = QLineEdit(StudentForm)
        self.input2.setObjectName(u"input2")

        self.fields.setWidget(2, QFormLayout.ItemRole.FieldRole, self.input2)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(StudentForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.submitButton = QPushButton(StudentForm)
        self.submitButton.setObjectName(u"submitButton")

        self.mainLayout.addWidget(self.submitButton)


        self.retranslateUi(StudentForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(StudentForm)
    # setupUi

    def retranslateUi(self, StudentForm):
        StudentForm.setWindowTitle(QCoreApplication.translate("StudentForm", u"Th\u00eam sinh vi\u00ean", None))
        self.heading.setText(QCoreApplication.translate("StudentForm", u"Th\u00eam sinh vi\u00ean", None))
        self.hintLabel.setText("")
        self.label0.setText(QCoreApplication.translate("StudentForm", u"M\u00e3 SV", None))
        self.label1.setText(QCoreApplication.translate("StudentForm", u"H\u1ecd v\u00e0 t\u00ean", None))
        self.label2.setText(QCoreApplication.translate("StudentForm", u"L\u1edbp", None))
        self.errorLabel.setText("")
        self.errorLabel.setStyleSheet(QCoreApplication.translate("StudentForm", u"color:#c32b38", None))
        self.submitButton.setText(QCoreApplication.translate("StudentForm", u"Th\u00eam sinh vi\u00ean", None))
    # retranslateUi

