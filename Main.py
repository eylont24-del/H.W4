from PySide6.QtWidgets import QApplication, QWidget

class student_grades(QWidget):
    def __init__(self):
        super().__init__()
        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []
        self.selected_file = 



app = QApplication()
window = QWidget()
window.resize(400, 200)
window.show()
app.exec()