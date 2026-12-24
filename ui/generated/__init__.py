# Sinh tự động bởi build_ui.py. Không sửa trực tiếp.
from PySide6 import QtWidgets
from .ui_accounts import Ui_AccountsForm
from .ui_grade import Ui_GradeForm
from .ui_grades import Ui_GradesForm
from .ui_help import Ui_HelpDialog
from .ui_login import Ui_LoginForm
from .ui_register import Ui_RegisterForm
from .ui_row_actions import Ui_RowActions
from .ui_row_check import Ui_RowCheck
from .ui_session import Ui_SessionForm
from .ui_sessions import Ui_SessionsForm
from .ui_statistics import Ui_StatisticsForm
from .ui_student import Ui_StudentForm
from .ui_students import Ui_StudentsForm
from .ui_subject import Ui_SubjectForm
from .ui_subjects import Ui_SubjectsForm
from .ui_window import Ui_WindowForm


class AccountsForm(QtWidgets.QWidget, Ui_AccountsForm):
    pass


class GradeForm(QtWidgets.QDialog, Ui_GradeForm):
    pass


class GradesForm(QtWidgets.QWidget, Ui_GradesForm):
    pass


class HelpDialog(QtWidgets.QDialog, Ui_HelpDialog):
    pass


class LoginForm(QtWidgets.QDialog, Ui_LoginForm):
    pass


class RegisterForm(QtWidgets.QDialog, Ui_RegisterForm):
    pass


class RowActions(QtWidgets.QWidget, Ui_RowActions):
    pass


class RowCheck(QtWidgets.QCheckBox, Ui_RowCheck):
    pass


class SessionForm(QtWidgets.QDialog, Ui_SessionForm):
    pass


class SessionsForm(QtWidgets.QWidget, Ui_SessionsForm):
    pass


class StatisticsForm(QtWidgets.QWidget, Ui_StatisticsForm):
    pass


class StudentForm(QtWidgets.QDialog, Ui_StudentForm):
    pass


class StudentsForm(QtWidgets.QWidget, Ui_StudentsForm):
    pass


class SubjectForm(QtWidgets.QDialog, Ui_SubjectForm):
    pass


class SubjectsForm(QtWidgets.QWidget, Ui_SubjectsForm):
    pass


class WindowForm(QtWidgets.QWidget, Ui_WindowForm):
    pass


FORMS = {
    "accounts": AccountsForm,
    "grade": GradeForm,
    "grades": GradesForm,
    "help": HelpDialog,
    "login": LoginForm,
    "register": RegisterForm,
    "row_actions": RowActions,
    "row_check": RowCheck,
    "session": SessionForm,
    "sessions": SessionsForm,
    "statistics": StatisticsForm,
    "student": StudentForm,
    "students": StudentsForm,
    "subject": SubjectForm,
    "subjects": SubjectsForm,
    "window": WindowForm,
}
