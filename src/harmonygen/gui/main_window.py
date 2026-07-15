from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from harmonygen.engine.engine import HarmonyEngine
from harmonygen.gui.widgets.drop_area import DropArea
from harmonygen.services.file_detector import FileDetector


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.engine = HarmonyEngine()

        self.audio_file = None
        self.chord_file = None

        self.setWindowTitle("HarmonyGen")
        self.resize(700, 500)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        title = QLabel("HarmonyGen")
        title.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
        """)

        self.drop_area = DropArea()
        self.drop_area.filesDropped.connect(self.process_files)

        self.select_button = QPushButton("Selecionar Arquivos")
        self.select_button.clicked.connect(self.select_files)

        self.audio_label = QLabel("🎵 Áudio: nenhum arquivo")
        self.chord_label = QLabel("📄 Cifra: nenhum arquivo")

        self.generate_button = QPushButton("GERAR")
        self.generate_button.setEnabled(False)
        self.generate_button.clicked.connect(self.generate)

        self.status = QLabel("Status: aguardando arquivos...")

        layout.addWidget(title)
        layout.addWidget(self.drop_area)
        layout.addWidget(self.select_button)

        layout.addSpacing(10)

        layout.addWidget(self.audio_label)
        layout.addWidget(self.chord_label)

        layout.addStretch()

        layout.addWidget(self.generate_button)
        layout.addWidget(self.status)

        central.setLayout(layout)

    def select_files(self):
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Selecionar Arquivos",
            "",
            "Todos os arquivos (*)",
        )

        if files:
            self.process_files(files)

    def process_files(self, files):

        detected = FileDetector.detect(files)

        self.audio_file = detected["audio"]
        self.chord_file = detected["chords"]

        if self.audio_file:
            self.audio_label.setText(
                f"🎵 Áudio: {Path(self.audio_file).name}"
            )
        else:
            self.audio_label.setText(
                "🎵 Áudio: não encontrado"
            )

        if self.chord_file:
            self.chord_label.setText(
                f"📄 Cifra: {Path(self.chord_file).name}"
            )
        else:
            self.chord_label.setText(
                "📄 Cifra: não encontrada"
            )

        ready = (
            self.audio_file is not None
            and self.chord_file is not None
        )

        self.generate_button.setEnabled(ready)

        if ready:
            self.status.setText("Status: Arquivos prontos.")
        else:
            self.status.setText("Status: Arquivos incompletos.")

    def generate(self):

        if not self.audio_file or not self.chord_file:
            return

        try:
            result = self.engine.process(
                self.audio_file,
                self.chord_file,
            )

            song = result.song
            event_count = sum(
                len(section.events)
                for section in song.sections
            )

            print("\n========================================")
            print("HarmonyGen")
            print("========================================")
            print(f"Título : {song.metadata.title}")
            print(f"Artista: {song.metadata.artist}")
            print(f"Tom    : {song.metadata.key}")
            print(f"BPM    : {song.metadata.tempo}")
            print(f"Capo   : {song.metadata.capo}")
            print(f"Eventos Engine : {event_count}")
            print("========================================\n")

            self.status.setText("Status: Processamento concluído.")

        except Exception as e:
            self.status.setText(f"Erro: {e}")
            print(e)

    def closeEvent(self, event):
        event.accept()


def run():
    app = QApplication([])

    window = MainWindow()
    window.show()

    app.exec()
