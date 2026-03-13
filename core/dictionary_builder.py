from collections import Counter
from core.tokenizer import Tokenizer


class DictionaryBuilder:

    @staticmethod
    def build(texts, path):

        counter = Counter()

        for text in texts:

            words = Tokenizer.tokenize(text)

            counter.update(words)

        with open(path, "w", encoding="utf-8") as f:

            for word, freq in counter.items():

                f.write(f"{word} {freq}\n")