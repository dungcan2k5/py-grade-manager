# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'subject.ui'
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

class Ui_SubjectForm(object):
    def setupUi(self, SubjectForm):
        if not SubjectForm.objectName():
            SubjectForm.setObjectName(u"SubjectForm")
        SubjectForm.resize(460, 236)
        self.mainLayout = QVBoxLayout(SubjectForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(SubjectForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(SubjectForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.label0 = QLabel(SubjectForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QLineEdit(SubjectForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(SubjectForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QLineEdit(SubjectForm)
        self.input1.setObjectName(u"input1")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(SubjectForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.submitButton = QPushButton(SubjectForm)
        self.submitButton.setObjectName(u"submitButton")

        self.mainLayout.addWidget(self.submitButton)


        self.retranslateUi(SubjectForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(SubjectForm)
    # setupUi

    def retranslateUi(self, SubjectForm):
        SubjectForm.setWindowTitle(QCoreApplication.translate("SubjectForm", u"Th\u00eam m\u00f4n thi", None))
        self.heading.setText(QCoreApplication.translate("SubjectForm", u"Th\u00eam m\u00f4n thi", None))
        self.hintLabel.setText("")
        self.label0.setText(QCoreApplication.translate("SubjectForm", u"M\u00e3 m\u00f4n", None))
        self.label1.setText(QCoreApplication.translate("SubjectForm", u"T\u00ean m\u00f4n thi", None))
        self.errorLabel.setText("")
        self.errorLabel.setStyleSheet(QCoreApplication.translate("SubjectForm", u"color:#c32b38", None))
        self.submitButton.setText(QCoreApplication.translate("SubjectForm", u"Th\u00eam m\u00f4n thi", None))
    # retranslateUi

