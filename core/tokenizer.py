import re


class Tokenizer:

    @staticmethod
    def tokenize(text):

        text = text.lower()

        return re.findall(r"\b\w+\b", text)