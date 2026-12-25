# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'window.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QListWidget, QListWidgetItem, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_WindowForm(object):
    def setupUi(self, WindowForm):
        if not WindowForm.objectName():
            WindowForm.setObjectName(u"WindowForm")
        WindowForm.resize(1280, 760)
        self.mainLayout = QHBoxLayout(WindowForm)
        self.mainLayout.setSpacing(0)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(0, 0, 0, 0)
        self.sidebarFrame = QFrame(WindowForm)
        self.sidebarFrame.setObjectName(u"sidebarFrame")
        self.sidebarFrame.setMinimumSize(QSize(248, 0))
        self.sidebarFrame.setMaximumSize(QSize(248, 16777215))
        self.sidebarLayout = QVBoxLayout(self.sidebarFrame)
        self.sidebarLayout.setSpacing(12)
        self.sidebarLayout.setObjectName(u"sidebarLayout")
        self.sidebarLayout.setContentsMargins(12, 16, 12, 16)
        self.brandRow = QHBoxLayout()
        self.brandRow.setSpacing(10)
        self.brandRow.setObjectName(u"brandRow")
        self.brandRow.setContentsMargins(4, -1, 4, -1)
        self.brandLogo = QLabel(self.sidebarFrame)
        self.brandLogo.setObjectName(u"brandLogo")
        self.brandLogo.setMinimumSize(QSize(34, 34))
        self.brandLogo.setMaximumSize(QSize(34, 34))

        self.brandRow.addWidget(self.brandLogo)

        self.brand = QLabel(self.sidebarFrame)
        self.brand.setObjectName(u"brand")

        self.brandRow.addWidget(self.brand)


        self.sidebarLayout.addLayout(self.brandRow)

        self.sidebarDivider = QFrame(self.sidebarFrame)
        self.sidebarDivider.setObjectName(u"sidebarDivider")
        self.sidebarDivider.setFrameShape(QFrame.HLine)

        self.sidebarLayout.addWidget(self.sidebarDivider)

        self.menu = QListWidget(self.sidebarFrame)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        QListWidgetItem(self.menu)
        self.menu.setObjectName(u"menu")
        self.menu.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.menu.setSpacing(2)
        self.menu.setIconSize(QSize(18, 18))

        self.sidebarLayout.addWidget(self.menu)

        self.userCard = QFrame(self.sidebarFrame)
        self.userCard.setObjectName(u"userCard")
        self.userCardLayout = QVBoxLayout(self.userCard)
        self.userCardLayout.setSpacing(10)
        self.userCardLayout.setObjectName(u"userCardLayout")
        self.userCardLayout.setContentsMargins(12, 12, 12, 12)
        self.userInfoRow = QHBoxLayout()
        self.userInfoRow.setSpacing(10)
        self.userInfoRow.setObjectName(u"userInfoRow")
        self.userAvatar = QLabel(self.userCard)
        self.userAvatar.setObjectName(u"userAvatar")
        self.userAvatar.setMinimumSize(QSize(34, 34))
        self.userAvatar.setMaximumSize(QSize(34, 34))

        self.userInfoRow.addWidget(self.userAvatar)

        self.userTextCol = QVBoxLayout()
        self.userTextCol.setSpacing(2)
        self.userTextCol.setObjectName(u"userTextCol")
        self.userLabel = QLabel(self.userCard)
        self.userLabel.setObjectName(u"userLabel")

        self.userTextCol.addWidget(self.userLabel)

        self.roleLabel = QLabel(self.userCard)
        self.roleLabel.setObjectName(u"roleLabel")

        self.userTextCol.addWidget(self.roleLabel)


        self.userInfoRow.addLayout(self.userTextCol)


        self.userCardLayout.addLayout(self.userInfoRow)

        self.logoutButton = QPushButton(self.userCard)
        self.logoutButton.setObjectName(u"logoutButton")
        self.logoutButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.userCardLayout.addWidget(self.logoutButton)


        self.sidebarLayout.addWidget(self.userCard)


        self.mainLayout.addWidget(self.sidebarFrame)

        self.rightPanel = QWidget(WindowForm)
        self.rightPanel.setObjectName(u"rightPanel")
        self.rightLayout = QVBoxLayout(self.rightPanel)
        self.rightLayout.setSpacing(0)
        self.rightLayout.setObjectName(u"rightLayout")
        self.rightLayout.setContentsMargins(0, 0, 0, 0)
        self.topHeader = QFrame(self.rightPanel)
        self.topHeader.setObjectName(u"topHeader")
        self.topHeader.setMinimumSize(QSize(0, 62))
        self.topHeader.setMaximumSize(QSize(16777215, 62))
        self.headerLayout = QHBoxLayout(self.topHeader)
        self.headerLayout.setSpacing(14)
        self.headerLayout.setObjectName(u"headerLayout")
        self.headerLayout.setContentsMargins(24, 8, 24, 8)
        self.appTitle = QLabel(self.topHeader)
        self.appTitle.setObjectName(u"appTitle")

        self.headerLayout.addWidget(self.appTitle)

        self.headerSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.headerLayout.addItem(self.headerSpacer)

        self.headerAvatar = QLabel(self.topHeader)
        self.headerAvatar.setObjectName(u"headerAvatar")
        self.headerAvatar.setMinimumSize(QSize(32, 32))
        self.headerAvatar.setMaximumSize(QSize(32, 32))

        self.headerLayout.addWidget(self.headerAvatar)

        self.headerUserCol = QVBoxLayout()
        self.headerUserCol.setSpacing(1)
        self.headerUserCol.setObjectName(u"headerUserCol")
        self.headerUserLabel = QLabel(self.topHeader)
        self.headerUserLabel.setObjectName(u"headerUserLabel")

        self.headerUserCol.addWidget(self.headerUserLabel)

        self.headerRoleLabel = QLabel(self.topHeader)
        self.headerRoleLabel.setObjectName(u"headerRoleLabel")

        self.headerUserCol.addWidget(self.headerRoleLabel)


        self.headerLayout.addLayout(self.headerUserCol)

        self.helpButton = QPushButton(self.topHeader)
        self.helpButton.setObjectName(u"helpButton")
        self.helpButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.headerLayout.addWidget(self.helpButton)


        self.rightLayout.addWidget(self.topHeader)

        self.contentArea = QWidget(self.rightPanel)
        self.contentArea.setObjectName(u"contentArea")
        self.contentLayout = QVBoxLayout(self.contentArea)
        self.contentLayout.setSpacing(12)
        self.contentLayout.setObjectName(u"contentLayout")
        self.contentLayout.setContentsMargins(24, 14, 24, 10)
        self.breadcrumbLabel = QLabel(self.contentArea)
        self.breadcrumbLabel.setObjectName(u"breadcrumbLabel")

        self.contentLayout.addWidget(self.breadcrumbLabel)

        self.pageContainer = QWidget(self.contentArea)
        self.pageContainer.setObjectName(u"pageContainer")
        self.pageLayout = QVBoxLayout(self.pageContainer)
        self.pageLayout.setSpacing(0)
        self.pageLayout.setObjectName(u"pageLayout")
        self.pageLayout.setContentsMargins(0, 0, 0, 0)

        self.contentLayout.addWidget(self.pageContainer)

        self.versionLabel = QLabel(self.contentArea)
        self.versionLabel.setObjectName(u"versionLabel")
        self.versionLabel.setAlignment(Qt.AlignRight|Qt.AlignVCenter)

        self.contentLayout.addWidget(self.versionLabel)


        self.rightLayout.addWidget(self.contentArea)


        self.mainLayout.addWidget(self.rightPanel)


        self.retranslateUi(WindowForm)

        QMetaObject.connectSlotsByName(WindowForm)
    # setupUi

    def retranslateUi(self, WindowForm):
        WindowForm.setWindowTitle(QCoreApplication.translate("WindowForm", u"EMS - Qu\u1ea3n L\u00fd \u0110i\u1ec3m Thi", None))
        self.brand.setText(QCoreApplication.translate("WindowForm", u"EMS - \u0110i\u1ec3m Thi", None))

        __sortingEnabled = self.menu.isSortingEnabled()
        self.menu.setSortingEnabled(False)
        ___qlistwidgetitem = self.menu.item(0)
        ___qlistwidgetitem.setText(QCoreApplication.translate("WindowForm", u"Qu\u1ea3n l\u00fd & Nh\u1eadp \u0111i\u1ec3m", None))
        ___qlistwidgetitem1 = self.menu.item(1)
        ___qlistwidgetitem1.setText(QCoreApplication.translate("WindowForm", u"Danh s\u00e1ch Sinh vi\u00ean", None))
        ___qlistwidgetitem2 = self.menu.item(2)
        ___qlistwidgetitem2.setText(QCoreApplication.translate("WindowForm", u"Danh m\u1ee5c M\u00f4n h\u1ecdc", None))
        ___qlistwidgetitem3 = self.menu.item(3)
        ___qlistwidgetitem3.setText(QCoreApplication.translate("WindowForm", u"Th\u1ed1ng k\u00ea & B\u00e1o c\u00e1o", None))
        ___qlistwidgetitem4 = self.menu.item(4)
        ___qlistwidgetitem4.setText(QCoreApplication.translate("WindowForm", u"Qu\u1ea3n l\u00fd T\u00e0i kho\u1ea3n", None))
        self.menu.setSortingEnabled(__sortingEnabled)

        self.userLabel.setText(QCoreApplication.translate("WindowForm", u"Ng\u01b0\u1eddi d\u00f9ng", None))
        self.roleLabel.setText(QCoreApplication.translate("WindowForm", u"[Vai tr\u00f2]", None))
        self.logoutButton.setText(QCoreApplication.translate("WindowForm", u"\u0110\u0103ng xu\u1ea5t", None))
        self.appTitle.setText(QCoreApplication.translate("WindowForm", u"EMS - QU\u1ea2N L\u00dd \u0110I\u1ec2M THI", None))
        self.headerUserLabel.setText(QCoreApplication.translate("WindowForm", u"Ph\u00f2ng \u0110\u00e0o T\u1ea1o", None))
        self.headerRoleLabel.setText(QCoreApplication.translate("WindowForm", u"Admin", None))
        self.helpButton.setText(QCoreApplication.translate("WindowForm", u"H\u01b0\u1edbng d\u1eabn", None))
        self.breadcrumbLabel.setText(QCoreApplication.translate("WindowForm", u"Trang ch\u1ee7  \u203a  Qu\u1ea3n l\u00fd & Nh\u1eadp \u0111i\u1ec3m", None))
        self.versionLabel.setText(QCoreApplication.translate("WindowForm", u"v1.0.0", None))
    # retranslateUi

