from PySide6.QtWidgets import (
    QApplication,
    QHeaderView,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QVBoxLayout,
    QWidget,QTableWidgetItem,
    QFileDialog,QLabel,
)
import os
from About import About

class student_grades(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName('mainWindow')

        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []
        self.selected_file = '' 

        self.setWindowTitle('Grades Correction')
        self.resize(600, 600)

        self.load_butten = QPushButton('load file')
        self.load_butten.setObjectName('loadButton')
        self.load_butten.clicked.connect(self.load_file)

        self.update_butten = QPushButton('update grades')
        self.update_butten.setObjectName('updateButton')
        self.update_butten.clicked.connect(self.update_file)

        self.about = QPushButton('About')
        self.about.setObjectName('aboutButton')
        self.about.clicked.connect(self.show_about)

        self.table = QTableWidget(50, 3)
        self.table.setObjectName('gradesTable')
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table.setHorizontalHeaderLabels(
            ['ID', 'Original Grades', 'Correct Grades']
        )

        self.bonus_input = QLineEdit()
        self.bonus_input.setObjectName('bonusInput')
        self.bonus_input.setPlaceholderText('Enter bunos points')
        self.bonus_input.returnPressed.connect(self.calculate_bonus)
        layout = QVBoxLayout(self)
        layout.addWidget(self.load_butten)
        layout.addWidget(self.table)
        layout.addWidget(self.bonus_input)
        layout.addWidget(self.update_butten)
        layout.addWidget(self.about)

    
    def load_file(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, 'Select File', '', 'CSV Files (*.csv)'
        )

        if file_name == '':
            return

        self.selected_file = file_name

        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []

        with open(self.selected_file, 'r') as f:
            next(f)

            for line in f:
                student_id, grade = line.strip().split(',')
                self.student_ids.append(student_id)
                self.original_grades.append(int(grade))
                self.corrected_grades.append(int(grade))

        self.fill_table()

        print(self.student_ids)
        print(self.original_grades) 

    def fill_table(self):
        self.table.clearContents()
        for i in range(len(self.student_ids)):
            self.table.setItem(i, 0, QTableWidgetItem(self.student_ids[i]))
            self.table.setItem(i, 1, QTableWidgetItem(str(self.original_grades[i])))
            self.table.setItem(i, 2, QTableWidgetItem(str(self.corrected_grades[i])))

    def calculate_bonus(self):
        bonus = int(self.bonus_input.text())
        print(bonus)

        self.corrected_grades = []

        for grade in self.original_grades:
            corrected_grade = grade + bonus

            if corrected_grade > 100:
                corrected_grade = 100

            self.corrected_grades.append(corrected_grade)

        print(self.corrected_grades)
        self.fill_table()

    def update_file(self):
        if self.selected_file == '':
            return

        with open(self.selected_file, 'w') as f:
            f.write('ID,Grade\n')

            for i in range(len(self.student_ids)):
                f.write(f'{self.student_ids[i]},{self.corrected_grades[i]}\n')
        print('File updated successfully')
        os.startfile(self.selected_file)

    def show_about(self):
        self.about_window = About()
        self.about_window.show()


def main():  
    app = QApplication([])

    with open('style.qss') as f:
        app.setStyleSheet(f.read())
        
    window = student_grades()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()

