
import sys
import subprocess
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt


def main():
    app = QApplication(sys.argv)

    window = QWidget()
    layout = QVBoxLayout(window)

    font = QFont()
    font.setPixelSize(40)

    label = QLabel("Windows 11 Contextual Menu Remover/Toggler ")
    label.setFont(font)
    label.setAlignment(Qt.AlignCenter)
    layout.addWidget(label)

    def execute_command(command):
        subprocess.run(command, check=True)

    def create_button(text, command):
        button = QPushButton(text)
        button.clicked.connect(lambda: execute_command(command))
        layout.addWidget(button)
        return button

    create_button("Revert to Windows 10 Contextual Menu", [
        "reg", "add", r"HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32",
        "/ve", "/d", "", "/f"
    ])

    create_button("Toggle Windows 11 Contextual Menu", [
        "reg.exe", "delete", r"HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}", "/f"
    ])

    window.setLayout(layout)
    window.show()
    
    sys.exit(app.exec())
    
if __name__ == '__main__':
    main()


