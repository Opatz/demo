import subprocess
import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PowerShell Test")

        layout = QVBoxLayout()

        self.button = QPushButton("Run PowerShell Script")
        self.button.clicked.connect(self.run_ps_script)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def run_ps_script(self):
        # Aufruf des PS1-Skripts
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", "..\script.ps1"])

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.resize(300, 100)
    window.show()
    sys.exit(app.exec())
