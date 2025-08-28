from PyQt6.QtWidgets import (
    QMainWindow,
    QTextEdit,
    QLineEdit,
    QPushButton,
    QApplication,
)
from PyQt6.QtCore import QObject, QThread, pyqtSignal
import sys

#from backend import Chatbot
from backend2 import LocalChatbot

class Worker(QObject):
    finished = pyqtSignal(str)

    def __init__(self, bot: LocalChatbot, text: str):
        super().__init__()
        self._bot = bot
        self._text = text

    def run(self):
        reply = self._bot(self._text)
        self.finished.emit(reply)


class ChatbotWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setMinimumSize(700, 500)

        self.chat_area = QTextEdit(self)
        self.chat_area.setGeometry(10, 10, 580, 320)
        self.chat_area.setReadOnly(True)

        self.input_field = QLineEdit(self)
        self.input_field.setGeometry(10, 340, 580, 40)
        self.input_field.returnPressed.connect(self.on_send_clicked)

        self.button = QPushButton("Send", self)
        self.button.setGeometry(600, 340, 80, 40)
        self.button.clicked.connect(self.on_send_clicked)

        self.bot = LocalChatbot

        self.setWindowTitle("Chatbot")
        self.show()

    def append_chat(self, who: str, text: str):
        self.chat_area.append(f"{who}: {text}")

    def on_send_clicked(self):
        text = self.input_field.text().strip()
        if not text:
            return
        self.append_chat("You", text)
        self.input_field.clear()
        self.button.setEnabled(False)
        self.input_field.setEnabled(False)

        self._thread = QThread(self)
        self._worker = Worker(self.bot, text)
        self._worker.moveToThread(self._thread)
        self._thread.started.connect(self._worker.run)
        self._worker.finished.connect(self.on_reply)
        self._worker.finished.connect(self._thread.quit)
        self._thread.finished.connect(self._worker.deleteLater)
        self._thread.finished.connect(self._thread.deleteLater)
        self._thread.start()

    def on_reply(self, reply: str):
        self.append_chat("Bot", reply)
        self.button.setEnabled(True)
        self.input_field.setEnabled(True)
        self.input_field.setFocus()


app = QApplication(sys.argv)
main_window = ChatbotWindow()
sys.exit(app.exec())