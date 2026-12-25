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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDialog,
    QFormLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_GradeForm(object):
    def setupUi(self, GradeForm):
        if not GradeForm.objectName():
            GradeForm.setObjectName(u"GradeForm")
        GradeForm.resize(480, 310)
        self.mainLayout = QVBoxLayout(GradeForm)
        self.mainLayout.setSpacing(14)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(24, 20, 24, 20)
        self.heading = QLabel(GradeForm)
        self.heading.setObjectName(u"heading")

        self.mainLayout.addWidget(self.heading)

        self.hintLabel = QLabel(GradeForm)
        self.hintLabel.setObjectName(u"hintLabel")

        self.mainLayout.addWidget(self.hintLabel)

        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields.setVerticalSpacing(12)
        self.fields.setHorizontalSpacing(14)
        self.label0 = QLabel(GradeForm)
        self.label0.setObjectName(u"label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label0)

        self.input0 = QComboBox(GradeForm)
        self.input0.setObjectName(u"input0")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input0)

        self.label1 = QLabel(GradeForm)
        self.label1.setObjectName(u"label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label1)

        self.input1 = QComboBox(GradeForm)
        self.input1.setObjectName(u"input1")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input1)

        self.label2 = QLabel(GradeForm)
        self.label2.setObjectName(u"label2")

        self.fields.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label2)

        self.input2 = QLineEdit(GradeForm)
        self.input2.setObjectName(u"input2")

        self.fields.setWidget(2, QFormLayout.ItemRole.FieldRole, self.input2)

        self.label3 = QLabel(GradeForm)
        self.label3.setObjectName(u"label3")

        self.fields.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label3)

        self.input3 = QCheckBox(GradeForm)
        self.input3.setObjectName(u"input3")

        self.fields.setWidget(3, QFormLayout.ItemRole.FieldRole, self.input3)


        self.mainLayout.addLayout(self.fields)

        self.errorLabel = QLabel(GradeForm)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.errorLabel)

        self.buttonRow = QHBoxLayout()
        self.buttonRow.setObjectName(u"buttonRow")
        self.btnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonRow.addItem(self.btnSpacer)

        self.cancelButton = QPushButton(GradeForm)
        self.cancelButton.setObjectName(u"cancelButton")

        self.buttonRow.addWidget(self.cancelButton)

        self.submitButton = QPushButton(GradeForm)
        self.submitButton.setObjectName(u"submitButton")

        self.buttonRow.addWidget(self.submitButton)


        self.mainLayout.addLayout(self.buttonRow)


        self.retranslateUi(GradeForm)

        self.submitButton.setDefault(True)


        QMetaObject.connectSlotsByName(GradeForm)
    # setupUi

    def retranslateUi(self, GradeForm):
        GradeForm.setWindowTitle(QCoreApplication.translate("GradeForm", u"Nh\u1eadp \u0111i\u1ec3m thi", None))
        self.heading.setText(QCoreApplication.translate("GradeForm", u"Nh\u1eadp \u0111i\u1ec3m thi", None))
        self.hintLabel.setText(QCoreApplication.translate("GradeForm", u"Nh\u1eadp \u0111i\u1ec3m t\u1eeb 0 \u0111\u1ebfn 10 (t\u1ed1i \u0111a 1 ch\u1eef s\u1ed1 th\u1eadp ph\u00e2n, VD: 8.5).", None))
        self.label0.setText(QCoreApplication.translate("GradeForm", u"Sinh vi\u00ean", None))
        self.label1.setText(QCoreApplication.translate("GradeForm", u"M\u00f4n h\u1ecdc", None))
        self.label2.setText(QCoreApplication.translate("GradeForm", u"\u0110i\u1ec3m thi", None))
        self.input2.setPlaceholderText(QCoreApplication.translate("GradeForm", u"VD: 8.5 (\u0111\u1ec3 tr\u1ed1ng n\u1ebfu c\u1ea5m thi s\u1ebd t\u1ef1 \u0111\u1eb7t 0.0)", None))
        self.label3.setText(QCoreApplication.translate("GradeForm", u"Tr\u1ea1ng th\u00e1i", None))
        self.input3.setText(QCoreApplication.translate("GradeForm", u"C\u1ea5m thi (b\u00f4i \u0111\u1ecf c\u1ea3 d\u00f2ng trong b\u1ea3ng \u0111i\u1ec3m)", None))
        self.errorLabel.setText("")
        self.cancelButton.setText(QCoreApplication.translate("GradeForm", u"H\u1ee7y", None))
        self.submitButton.setText(QCoreApplication.translate("GradeForm", u"L\u01b0u \u0111i\u1ec3m", None))
        self.submitButton.setProperty(u"variant", QCoreApplication.translate("GradeForm", u"primary", None))
    # retranslateUi

