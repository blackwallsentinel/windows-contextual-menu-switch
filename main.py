
import sys
import subprocess
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QStatusBar, QToolBar, QMessageBox
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Windows 11 Context Menu Remover/Toggler")
    app.setApplicationVersion("1.1")

    window = QWidget()
    layout = QVBoxLayout(window)

    toolbar = QToolBar("Toolbar")
    about_action = toolbar.addAction("About")
    about_action.triggered.connect(lambda: QMessageBox.information(window, "About", "This software is available for FREE at <a href=\"https://github.com/blackwallsentinel\">https://github.com/blackwallsentinel</a>"))
    layout.addWidget(toolbar)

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
        button.setMinimumWidth(200)
        button.setMinimumHeight(100)
        button.clicked.connect(lambda: execute_command(command))
        return button

    button_layout = QHBoxLayout()
   
    button_layout.addWidget(create_button("Toggle Windows 11 Contextual Menu", [
        "reg.exe", "delete", r"HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}", "/f"]
    ))
    #reg.exe delete HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2} /f
    button_layout.addWidget(create_button("Revert to Windows 10 Contextual Menu", [
        "reg", "add", r"HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32",
        "/ve", "/d", "", "/f"]
    ))
    #reg add HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32 /ve /d /f
    layout.addLayout(button_layout)    
    window.setLayout(layout)
    window.show()
    
    sys.exit(app.exec())
    
if __name__ == '__main__':
    main()

