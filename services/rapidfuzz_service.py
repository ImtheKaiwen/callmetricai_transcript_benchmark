from rapidfuzz import process, fuzz


class RapidFuzzService:

    def __init__(self, dictionary):

        self.dictionary = dictionary

    def correct_word(self, word):

        match = process.extractOne(
            word,
            self.dictionary,
            scorer=fuzz.ratio
        )

        if match and match[1] > 80:
            return match[0]

        return word

    def correct_sentence(self, words):

        return [self.correct_word(w) for w in words]