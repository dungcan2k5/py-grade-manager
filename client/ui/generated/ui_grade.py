# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'grade.ui'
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

class Ui_GradeForm(object):
    def setupUi(self, GradeForm):
        if not GradeForm.objectName():
            GradeForm.setObjectName(u"GradeForm")
        GradeForm.resize(460, 236)
        self.mainLayout = QVBoxLayout(GradeForm)
        self.mainLayout.setObjectName(u"mainLayout")
        self.heading = QLabel(GradeForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(GradeForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.label0 = QLabel(GradeForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QComboBox(GradeForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(GradeForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QLineEdit(GradeForm)
        self.input1.setObjectName(u"input1")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(GradeForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.submitButton = QPushButton(GradeForm)
        self.submitButton.setObjectName(u"submitButton")

        self.mainLayout.addWidget(self.submitButton)


        self.retranslateUi(GradeForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(GradeForm)
    # setupUi

    def retranslateUi(self, GradeForm):
        GradeForm.setWindowTitle(QCoreApplication.translate("GradeForm", u"Nh\u1eadp \u0111i\u1ec3m", None))
        self.heading.setText(QCoreApplication.translate("GradeForm", u"Nh\u1eadp \u0111i\u1ec3m", None))
        self.hintLabel.setText(QCoreApplication.translate("GradeForm", u"Ca thi", None))
        self.label0.setText(QCoreApplication.translate("GradeForm", u"Sinh vi\u00ean", None))
        self.label1.setText(QCoreApplication.translate("GradeForm", u"\u0110i\u1ec3m thi", None))
        self.errorLabel.setText("")
        self.errorLabel.setStyleSheet(QCoreApplication.translate("GradeForm", u"color:#c32b38", None))
        self.submitButton.setText(QCoreApplication.translate("GradeForm", u"Nh\u1eadp \u0111i\u1ec3m", None))
    # retranslateUi

