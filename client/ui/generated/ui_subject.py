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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_SubjectForm(object):
    def setupUi(self, SubjectForm):
        if not SubjectForm.objectName():
            SubjectForm.setObjectName(u"SubjectForm")
        SubjectForm.resize(460, 210)
        self.mainLayout = QVBoxLayout(SubjectForm)
        self.mainLayout.setSpacing(14)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(24, 20, 24, 20)
        self.heading = QLabel(SubjectForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(SubjectForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.fields.setHorizontalSpacing(14)
        self.label0 = QLabel(SubjectForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QLineEdit(SubjectForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(SubjectForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.buttonRow = QHBoxLayout()
        self.buttonRow.setObjectName(u"buttonRow")
        self.btnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonRow.addItem(self.btnSpacer)

        self.cancelButton = QPushButton(SubjectForm)
        self.cancelButton.setObjectName(u"cancelButton")

        self.buttonRow.addWidget(self.cancelButton)

        self.submitButton = QPushButton(SubjectForm)
        self.submitButton.setObjectName(u"submitButton")

        self.buttonRow.addWidget(self.submitButton)


        self.mainLayout.addLayout(self.buttonRow)


        self.retranslateUi(SubjectForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(SubjectForm)
    # setupUi

    def retranslateUi(self, SubjectForm):
        SubjectForm.setWindowTitle(QCoreApplication.translate("SubjectForm", u"Th\u00eam m\u00f4n h\u1ecdc", None))
        self.heading.setText(QCoreApplication.translate("SubjectForm", u"Th\u00eam m\u00f4n h\u1ecdc", None))
        self.hintLabel.setText(QCoreApplication.translate("SubjectForm", u"M\u00e3 m\u00f4n h\u1ecdc s\u1ebd \u0111\u01b0\u1ee3c c\u01a1 s\u1edf d\u1eef li\u1ec7u t\u1ef1 \u0111\u1ed9ng c\u1ea5p ph\u00e1t.", None))
        self.label0.setText(QCoreApplication.translate("SubjectForm", u"T\u00ean m\u00f4n h\u1ecdc", None))
        self.input0.setPlaceholderText(QCoreApplication.translate("SubjectForm", u"VD: L\u1eadp tr\u00ecnh Python", None))
        self.errorLabel.setText("")
        self.cancelButton.setText(QCoreApplication.translate("SubjectForm", u"H\u1ee7y", None))
        self.submitButton.setText(QCoreApplication.translate("SubjectForm", u"Th\u00eam m\u00f4n h\u1ecdc", None))
        self.submitButton.setProperty(u"variant", QCoreApplication.translate("SubjectForm", u"primary", None))
    # retranslateUi

