from PySide6.QtWidgets import (
    QApplication,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QVBoxLayout,
    QWidget,
)

class student_grades(QWidget):
    def __init__(self):
        super().__init__()

        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []
        self.selected_file = '' 

        self.setWindowTitle('Grades Correction')
        self.resize(360, 600)

        self.load_butten = QPushButton('load file')

        self.update_butten = QPushButton('update grades')

        self.about = QPushButton('About')

        self.table = QTableWidget(50, 3)
        self.table.setHorizontalHeaderLabels(
            ['ID', 'Original Grades', 'Correct Grades']
        )

        self.bonus_input = QLineEdit()
        self.bonus_input.setPlaceholderText('Enter bunos points')

        layout = QVBoxLayout(self)
        layout.addWidget(self.load_butten)
        layout.addWidget(self.table)
        layout.addWidget(self.bonus_input)
        layout.addWidget(self.update_butten)
        layout.addWidget(self.about)

def main():  
    app = QApplication([])
    window = student_grades()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()
