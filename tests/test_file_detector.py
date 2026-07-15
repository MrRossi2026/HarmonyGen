from harmonygen.services.file_detector import FileDetector


def test_detect_files():

    files = [
        "Perfect.mp3",
        "Perfect.onsong",
    ]

    result = FileDetector.detect(files)

    assert result["audio"] == "Perfect.mp3"
    assert result["chords"] == "Perfect.onsong"