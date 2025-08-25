from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QVBoxLayout, QWidget, QPushButton, QTextEdit, QLineEdit
import sys
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

class ChatbotGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

        self.chatbot = ChatBot("Asistent")
        trainer = ChatterBotCorpusTrainer(self.chatbot)
        trainer.train("chatterbot.corpus.english")

    def initUI(self):
        self.setWindowTitle("Chatbot")
        self.setGeometry(100, 100, 400, 400)

        layout = QVBoxLayout()

        self.chatBox = QTextEdit(self)
        self.chatBox.setReadOnly(True)
        layout.addWidget(self.chatBox)

        self.inputField = QLineEdit(self)
        layout.addWidget(self.inputField)

        sendButton = QPushButton("Trimite", self)
        sendButton.clicked.connect(self.getResponse)
        layout.addWidget(sendButton)

        self.setLayout(layout)

    def getResponse(self):
        user_input = self.inputField.text()
        response = self.chatbot.get_response(user_input)
        self.chatBox.append("Tu: " + user_input)
        self.chatBox.append("Chatbot: " + str(response))
        self.inputField.clear()

app = QApplication(sys.argv)
window = ChatbotGUI()
window.show()
sys.exit(app.exec_())