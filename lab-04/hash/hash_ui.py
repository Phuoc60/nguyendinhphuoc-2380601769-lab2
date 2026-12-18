import sys
import hashlib
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel,
                             QLineEdit, QComboBox, QPushButton, QTextEdit)

class HashApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Công cụ băm (Hash)")
        self.resize(520, 280)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Nhập chuỗi cần băm:"))
        self.input_text = QLineEdit()
        layout.addWidget(self.input_text)

        layout.addWidget(QLabel("Chọn thuật toán:"))
        self.algo_box = QComboBox()
        self.algo_box.addItems(["MD5", "SHA-256", "SHA-3", "BLAKE2"])
        layout.addWidget(self.algo_box)

        self.btn_hash = QPushButton("Băm")
        self.btn_hash.clicked.connect(self.compute_hash)
        layout.addWidget(self.btn_hash)

        layout.addWidget(QLabel("Kết quả:"))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        layout.addWidget(self.output)

        self.setLayout(layout)

    def compute_hash(self):
        data = self.input_text.text().encode('utf-8')
        algo = self.algo_box.currentText()

        if algo == "MD5":
            h = hashlib.md5(data)
        elif algo == "SHA-256":
            h = hashlib.sha256(data)
        elif algo == "SHA-3":
            h = hashlib.sha3_256(data)
        else:
            h = hashlib.blake2b(data, digest_size=64)

        self.output.setText(h.hexdigest())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HashApp()
    window.show()
    sys.exit(app.exec_())