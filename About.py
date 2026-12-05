from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton


class About(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName('aboutWindow')

        self.setWindowTitle('About')
        self.resize(350, 150)

        self.title = QLabel('Grades Correction')
        self.title.setObjectName('aboutTitle')

        self.link = QLabel(
            '<a href="https://github.com/eylont24-del/H.W4">'
            'GitHub Repository</a>'
        )
        self.link.setObjectName('githubLink')

        self.link.setOpenExternalLinks(True)

        layout = QVBoxLayout(self)
        layout.addWidget(self.title)
        layout.addWidget(self.link)