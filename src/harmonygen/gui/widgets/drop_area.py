from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class DropArea(QFrame):
    filesDropped = Signal(list)

    def __init__(self):
        super().__init__()

        self.setAcceptDrops(True)
        self.setMinimumHeight(220)

        self.setStyleSheet("""
            QFrame {
                border: 2px dashed #888;
                border-radius: 12px;
                background-color: #fafafa;
            }

            QFrame:hover {
                border: 2px dashed #4A90E2;
            }
        """)

        layout = QVBoxLayout(self)

        label = QLabel(
            "📂\n\n"
            "Arraste seus arquivos aqui\n\n"
            "ou utilize o botão abaixo"
        )

        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        label.setStyleSheet("""
            font-size:16px;
        """)

        layout.addWidget(label)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        files = []

        for url in event.mimeData().urls():
            if url.isLocalFile():
                files.append(url.toLocalFile())

        self.filesDropped.emit(files)