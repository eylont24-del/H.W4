from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit ,QTableWidget

class student_grades(QWidget):
    def __init__(self):
        super().__init__()

        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []
        self.selected_file = '' 

        self.setWindowTitle('Grades Correction')
        self.resize(800, 600)

        self.load_butten = QPushButton('load file')

        self.update_butten = QPushButton('update grades')

        self.about = QPushButton('About')

        self.table = QTableWidget(50, 3)
        self.table.setHorizontalHeaderLabels(
            ['ID', 'Original Grades', 'Correct Grades']
        )




app = QApplication([])
window = QWidget()
window.resize(400, 200)
window.show()
app.exec()