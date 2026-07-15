from harmonygen.parser.metadata_normalizer import MetadataNormalizer


def test_portuguese():

    normalizer = MetadataNormalizer()

    data = {
        "Título": "Evidências",
        "Artista": "Chitãozinho & Xororó",
        "Tom": "A"
    }

    result = normalizer.normalize(data)

    assert result["title"] == "Evidências"
    assert result["artist"] == "Chitãozinho & Xororó"
    assert result["key"] == "A"


def test_french():

    normalizer = MetadataNormalizer()

    data = {
        "Titre": "Perfect",
        "Artiste": "Ed Sheeran"
    }

    result = normalizer.normalize(data)

    assert result["title"] == "Perfect"
    assert result["artist"] == "Ed Sheeran"


def test_english():

    normalizer = MetadataNormalizer()

    data = {
        "Title": "Perfect",
        "Artist": "Ed Sheeran"
    }

    result = normalizer.normalize(data)

    assert result["title"] == "Perfect"
    assert result["artist"] == "Ed Sheeran"