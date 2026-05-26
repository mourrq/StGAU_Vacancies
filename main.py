import os
import sys

from PyQt6 import QtWidgets, QtCore, QtGui
from diplom_all import Ui_MainWindow
from create_vacancy import Ui_Vacancy_Window
from about_program import Ui_MainWindow1
from autho import Ui_AuthentificationWindow
from update_status import Ui_DeleteWindow  
from db import get_candidates, get_positions, add_vacancy, get_vacancies_for_status, get_unique_statuses, update_vacancy_status

def resource_path(relative_path):
        try:
                base_path = sys._MEIPASS
        except Exception:
                base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

CORRECT_LOGIN = "assistant"
CORRECT_PASSWORD = "stgauWork26"

class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        app.setWindowIcon(QtGui.QIcon(resource_path("icon/stgau.ico")))
        self.verticalLayout = self.verticalLayout_2
        self.create_window = None
        self.about_window = None
        

        candidates, files_dict = get_candidates()
        for candidate in candidates:
            candidate_id = candidate[0]
            self.add_candidate(candidate, files_dict.get(candidate_id, []))

        positions = get_positions()
        self.cmb_special.clear()
        self.cmb_special.addItem("Все специализации")
        self.cmb_special.addItems(positions)

        self.lbl_main.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.lbl_create.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.lbl_prog.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.lbl_main.mousePressEvent = self.open_main
        self.lbl_create.mousePressEvent = self.open_create_vacancy
        self.lbl_prog.mousePressEvent = self.open_about_program

        self.cmb_alfabet.currentIndexChanged.connect(self.apply_filters)
        self.cmb_date.currentIndexChanged.connect(self.apply_filters)
        self.cmb_special.currentIndexChanged.connect(self.apply_filters)
        self.btn_refresh.clicked.connect(self.refresh_vacancies)

    def refresh_vacancies(self):
        for i in reversed(range(self.verticalLayout_2.count())):
            widget = self.verticalLayout_2.itemAt(i).widget()
            if widget:
                widget.setParent(None)
        
        candidates, files_dict = get_candidates()
        for candidate in candidates:
            candidate_id = candidate[0]
            self.add_candidate(candidate, files_dict.get(candidate_id, []))
    
    def apply_filters(self):
        for i in reversed(range(self.verticalLayout_2.count())):
            widget = self.verticalLayout_2.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        alfabet = self.cmb_alfabet.currentText()
        date_order = self.cmb_date.currentText()
        position_filter = self.cmb_special.currentText()

        candidates, files = get_candidates()

        if position_filter != "Все специализации":
            candidates = [c for c in candidates if c[8] == position_filter]

        if alfabet == "А-Я":
            candidates.sort(key=lambda x: x[2])
        elif alfabet == "Я-А":
            candidates.sort(key=lambda x: x[2], reverse=True)

        if date_order == "Раньше":
            candidates.sort(key=lambda x: x[9])
        elif date_order == "Позже":
            candidates.sort(key=lambda x: x[9], reverse=True)

        for candidate in candidates:
            candidate_id = candidate[0]
            self.add_candidate(candidate, files.get(candidate_id, []))

    def add_candidate(self, candidate, files):
        frm_vacancy = QtWidgets.QFrame(self.scrollAreaWidgetContents)
        frm_vacancy.setStyleSheet("border: 3px solid rgb(236, 224, 181); border-radius: 20px;")
        frm_vacancy.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        frm_vacancy.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)

        main_layout = QtWidgets.QVBoxLayout(frm_vacancy)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        lbl_title_vacancy = QtWidgets.QLabel(candidate[8] or "Должность не указана")
        lbl_title_vacancy.setFont(QtGui.QFont("Roboto", 20))
        lbl_title_vacancy.setStyleSheet("color: rgb(103, 67, 12); border: 0px;")
        main_layout.addWidget(lbl_title_vacancy)

        frm_info = QtWidgets.QFrame()
        frm_info_layout = QtWidgets.QVBoxLayout(frm_info)
        frm_info_layout.setSpacing(5)
        frm_info.setStyleSheet('border: 0px;')
        frm_info_layout.setContentsMargins(0, 0, 0, 0)

        lbl_name = QtWidgets.QLabel(f"{candidate[2]} {candidate[1]} {candidate[3]}")
        lbl_name.setFont(QtGui.QFont("Roboto", 16))
        lbl_name.setStyleSheet("color: rgb(103, 67, 12); border: 0px;")
        lbl_name.setWordWrap(True)
        frm_info_layout.addWidget(lbl_name)

        age = int(candidate[10]) if candidate[10] else "не указан"

        lbl_exper = QtWidgets.QLabel(
            f"Возраст: {age} лет\nСтаж: {candidate[7]}"
        )

        lbl_exper.setFont(QtGui.QFont("Roboto", 16))
        lbl_exper.setStyleSheet("color: rgb(103, 67, 12); border: 0px;")
        lbl_exper.setWordWrap(True)
        lbl_exper.setSizePolicy(QtWidgets.QSizePolicy.Policy.Preferred, QtWidgets.QSizePolicy.Policy.Preferred)
        frm_info_layout.addWidget(lbl_exper)

        info_labels = [
            f"Образование: {candidate[6]}",
            f"Телефон: {candidate[5]}",
            f"Email: {candidate[4]}",
            f"Дата подачи: {candidate[9].strftime('%d.%m.%Y') if candidate[9] else 'Дата не указана'}"
        ]

        for text in info_labels:
            lbl = QtWidgets.QLabel(text)
            lbl.setFont(QtGui.QFont("Roboto", 16))
            lbl.setStyleSheet("color: rgb(103, 67, 12); border: 0px;")
            lbl.setWordWrap(True)
            frm_info_layout.addWidget(lbl)

        main_layout.addWidget(frm_info)

        wid_doc = QtWidgets.QWidget()
        doc_layout = QtWidgets.QHBoxLayout(wid_doc)
        doc_layout.setContentsMargins(0, 0, 0, 0)
        doc_layout.setSpacing(10)
        doc_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeft)
        wid_doc.setStyleSheet("border: 0px; margin-left: 0px;")

        for file_path in files:
            doc_label = QtWidgets.QLabel(f"<a href='{file_path}'>{file_path.split('/')[-1]}</a>")
            doc_label.setFont(QtGui.QFont("Roboto", 14))
            doc_label.setStyleSheet("border: 3px solid rgb(236, 224, 181); border-radius: 15px; padding: 5px;")
            doc_label.setMaximumWidth(150)
            doc_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
            doc_label.setTextInteractionFlags(QtCore.Qt.TextInteractionFlag.TextBrowserInteraction)
            doc_label.setOpenExternalLinks(True)
            doc_layout.addWidget(doc_label)

        main_layout.addWidget(wid_doc)
        self.verticalLayout_2.addWidget(frm_vacancy)

    def open_main(self, event):
        self.show()

    def open_create_vacancy(self, event):
        if self.create_window is None:
            self.create_window = CreateVacancyWindow(self)
        self.create_window.show()
        self.hide()

    def open_about_program(self, event):
        if self.about_window is None:
            self.about_window = AboutProgramWindow(self)
        self.about_window.show()
        self.hide()


class CreateVacancyWindow(QtWidgets.QMainWindow, Ui_Vacancy_Window):
    def __init__(self, main_window):
        super().__init__()
        self.setupUi(self)
        self.main_window = main_window
        self.about_window = None
        self.btn.clicked.connect(self.save_vacancy)
        self.status_window = None

        self.btn_change_status.clicked.connect(self.open_status_window)

        self.lbl_main.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.lbl_create.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.lbl_prog.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)

        self.lbl_main.mousePressEvent = self.open_main
        self.lbl_create.mousePressEvent = self.open_create_vacancy
        self.lbl_prog.mousePressEvent = self.open_about_program

    def save_vacancy(self):
        position = self.line_special.text().strip()
        requirements = self.txted_req.toPlainText().strip()
        responsibilities = self.txted_duty.toPlainText().strip()
        
        salary_from = self.line_salary_from.text().strip() if hasattr(self, 'line_salary_from') else ""
        salary_to = self.line_salary_to.text().strip() if hasattr(self, 'line_salary_to') else ""
        
        if not position or not requirements or not responsibilities:
            QtWidgets.QMessageBox.warning(
                self,
                "Ошибка",
                "Заполните все обязательные поля (Должность, Требования, Обязанности)"
            )
            return
        
        salary_min = None
        salary_max = None
        
        if salary_from:
            try:
                salary_min = int(salary_from)
            except ValueError:
                QtWidgets.QMessageBox.warning(
                    self,
                    "Ошибка",
                    "Зарплата 'от' должна быть числом"
                )
                return
        
        if salary_to:
            try:
                salary_max = int(salary_to)
            except ValueError:
                QtWidgets.QMessageBox.warning(
                    self,
                    "Ошибка",
                    "Зарплата 'до' должна быть числом"
                )
                return
        
        if salary_min is not None and salary_max is not None and salary_min > salary_max:
            QtWidgets.QMessageBox.warning(
                self,
                "Ошибка",
                "Минимальная зарплата не может быть больше максимальной"
            )
            return
        
        try:
            from db import add_vacancy
            add_vacancy(position, requirements, responsibilities, salary_min, salary_max)
            
            QtWidgets.QMessageBox.information(
                self,
                "Готово",
                "Вакансия успешно добавлена"
            )
            
            self.line_special.clear()
            self.txted_req.clear()
            self.txted_duty.clear()
            if hasattr(self, 'line_salary_from'):
                self.line_salary_from.clear()
            if hasattr(self, 'line_salary_to'):
                self.line_salary_to.clear()
            
            return 
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self,
                "Ошибка БД",
                str(e)
            )
            return

    def open_main(self, event):
        self.main_window.show()
        self.close()

    def open_create_vacancy(self, event):
        pass

    def open_about_program(self, event):
        if self.about_window is None:
            self.about_window = AboutProgramWindow(self.main_window)
        self.about_window.show()
        self.close()

    def open_status_window(self):
            if self.status_window is None:
                self.status_window = ChangeStatusWindow(self)
            self.status_window.show()


class AboutProgramWindow(QtWidgets.QMainWindow, Ui_MainWindow1):
    def __init__(self, main_window):
        super().__init__()
        self.setupUi(self)
        self.main_window = main_window
        self.create_window = None

        self.lbl_main.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.lbl_create.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.lbl_prog.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)

        self.lbl_main.mousePressEvent = self.open_main
        self.lbl_create.mousePressEvent = self.open_create_vacancy
        self.lbl_prog.mousePressEvent = self.open_about_program

    def open_main(self, event):
        self.main_window.show()
        self.close()

    def open_create_vacancy(self, event):
        if self.create_window is None:
            self.create_window = CreateVacancyWindow(self.main_window)
        self.create_window.show()
        self.close()

    def open_about_program(self, event):
        pass

class AuthWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AuthentificationWindow()
        self.ui.setupUi(self)
        self.setWindowIcon(QtGui.QIcon(resource_path("icon/stgau.ico")))
        self.ui.line_pass.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)
        self.ui.btn.clicked.connect(self.check_credentials)

    def check_credentials(self):
        login = self.ui.line_log.text() # получаем текст из объектов
        password = self.ui.line_pass.text()

        if login == CORRECT_LOGIN and password == CORRECT_PASSWORD:
            self.open_main_window()
        else:
            QtWidgets.QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль")

    def open_main_window(self):
        self.main_window = MainWindow()
        self.main_window.show()
        self.close()

class ChangeStatusWindow(QtWidgets.QMainWindow, Ui_DeleteWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        
        self.cmb_vacancy = self.cmb_position 
        self.cmb_status = self.comboBox_2 
        
        self.load_statuses()
        
        self.load_vacancies()
        
        self.pushButton.clicked.connect(self.change_status)
    
    def load_vacancies(self):
        self.cmb_vacancy.clear()
        vacancies = get_vacancies_for_status()
        
        if not vacancies:
            self.cmb_vacancy.addItem("Нет вакансий", None)
            return
        
        for vac_id, vac_name in vacancies:
            self.cmb_vacancy.addItem(vac_name, vac_id)
    
    def load_statuses(self):
        self.cmb_status.clear()
        self.cmb_status.addItem("active")
        self.cmb_status.addItem("inactive")
    
    def change_status(self):
        if self.cmb_vacancy.currentIndex() < 0 or self.cmb_vacancy.currentData() is None:
            QtWidgets.QMessageBox.warning(
                self, 
                "Ошибка", 
                "Выберите вакансию для изменения"
            )
            return
        
        if self.cmb_status.currentIndex() < 0:
            QtWidgets.QMessageBox.warning(
                self, 
                "Ошибка", 
                "Выберите статус"
            )
            return
        
        vacancy_id = self.cmb_vacancy.currentData()
        vacancy_name = self.cmb_vacancy.currentText()
        new_status = self.cmb_status.currentText()
        
        reply = QtWidgets.QMessageBox.question(
            self, 
            "Подтверждение", 
            f"Изменить статус вакансии\n'{vacancy_name}'\nна '{new_status}'?",
            QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
        )
        
        if reply == QtWidgets.QMessageBox.StandardButton.Yes:
            success = update_vacancy_status(vacancy_id, new_status)
            if success:
                QtWidgets.QMessageBox.information(
                    self, 
                    "Успех", 
                    f"Статус вакансии изменён на '{new_status}'"
                )
            else:
                QtWidgets.QMessageBox.critical(
                    self, 
                    "Ошибка", 
                    "Не удалось изменить статус вакансии"
                )

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    auth_window = AuthWindow()
    auth_window.show()
    sys.exit(app.exec())
