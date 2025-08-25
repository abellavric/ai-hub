import sys
import pyttsx3
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton

class TextToSpeechApp(QWidget):
    def __init__(self):
        super().__init__()
        
        self.initUI()
        self.engine = pyttsx3.init()
        
    def initUI(self):
        self.setWindowTitle("Text-to-Speech")
        self.setGeometry(100, 100, 400, 200)
        
        layout = QVBoxLayout()
        
        self.label = QLabel("Introduceți textul:")
        layout.addWidget(self.label)
        
        self.text_input = QLineEdit()
        layout.addWidget(self.text_input)
        
        self.speak_button = QPushButton("Redă Text")
        self.speak_button.clicked.connect(self.speak_text)
        layout.addWidget(self.speak_button)
        
        self.setLayout(layout)
        
    def speak_text(self):
        text = self.text_input.text()
        if text:
            self.engine.say(text)
            self.engine.runAndWait()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TextToSpeechApp()
    window.show()
    sys.exit(app.exec())
