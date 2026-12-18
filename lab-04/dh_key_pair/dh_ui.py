import os
import sys
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel,
                             QPushButton, QTextEdit)
from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives import serialization

# File .pem luôn nằm cùng thư mục với dh_ui.py
PEM_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "server_public_key.pem")

# ===== Phần SERVER (giống server.py) =====
def generate_dh_parameters():
    return dh.generate_parameters(generator=2, key_size=2048)

def generate_server_key_pair(parameters):
    private_key = parameters.generate_private_key()
    public_key = private_key.public_key()
    return private_key, public_key

# ===== Phần CLIENT (giống client.py) =====
def generate_client_key_pair(parameters):
    private_key = parameters.generate_private_key()
    public_key = private_key.public_key()
    return private_key, public_key

def derive_shared_secret(private_key, server_public_key):
    return private_key.exchange(server_public_key)


# Chạy server trong luồng riêng vì sinh tham số 2048-bit mất vài giây
class ServerThread(QThread):
    done = pyqtSignal(str)

    def run(self):
        parameters = generate_dh_parameters()
        private_key, public_key = generate_server_key_pair(parameters)
        pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        with open(PEM_PATH, "wb") as f:
            f.write(pem)
        self.done.emit(pem.decode())


class DHApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Trao đổi khoá Diffie-Hellman")
        self.resize(640, 520)

        layout = QVBoxLayout()

        self.btn_server = QPushButton("1. Server: tạo khoá và lưu server_public_key.pem")
        self.btn_server.clicked.connect(self.run_server)
        layout.addWidget(self.btn_server)

        layout.addWidget(QLabel("Khoá công khai của server (PEM):"))
        self.pem_view = QTextEdit()
        self.pem_view.setReadOnly(True)
        layout.addWidget(self.pem_view)

        self.btn_client = QPushButton("2. Client: đọc khoá server và tính Shared Secret")
        self.btn_client.clicked.connect(self.run_client)
        layout.addWidget(self.btn_client)

        layout.addWidget(QLabel("Shared Secret (hex):"))
        self.secret_view = QTextEdit()
        self.secret_view.setReadOnly(True)
        layout.addWidget(self.secret_view)

        self.status = QLabel("Sẵn sàng.")
        layout.addWidget(self.status)

        self.setLayout(layout)

    def run_server(self):
        self.btn_server.setEnabled(False)
        self.status.setText("Đang sinh tham số DH 2048-bit, vui lòng chờ...")
        self.thread = ServerThread()
        self.thread.done.connect(self.server_done)
        self.thread.start()

    def server_done(self, pem):
        self.pem_view.setText(pem)
        self.status.setText("Đã tạo và lưu server_public_key.pem.")
        self.btn_server.setEnabled(True)

    def run_client(self):
        if not os.path.exists(PEM_PATH):
            self.status.setText("Chưa có server_public_key.pem. Hãy bấm nút 1 trước.")
            return
        with open(PEM_PATH, "rb") as f:
            server_public_key = serialization.load_pem_public_key(f.read())

        parameters = server_public_key.parameters()
        private_key, public_key = generate_client_key_pair(parameters)
        shared_secret = derive_shared_secret(private_key, server_public_key)

        self.secret_view.setText(shared_secret.hex())
        self.status.setText("Client đã tính xong Shared Secret.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DHApp()
    window.show()
    sys.exit(app.exec_())