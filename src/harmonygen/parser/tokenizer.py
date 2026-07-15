from harmonygen.parser.line import Line


class Tokenizer:

    def tokenize(self, text: str) -> list[Line]:

        lines = []

        for number, raw in enumerate(text.splitlines(), start=1):
            lines.append(
                Line(
                    number=number,
                    text=raw.rstrip(),
                )
            )

        return lines