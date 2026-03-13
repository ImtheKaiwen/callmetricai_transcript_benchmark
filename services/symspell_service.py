from symspellpy import SymSpell, Verbosity


class SymSpellService:

    def __init__(self, dictionary_path):

        self.sym_spell = SymSpell(max_dictionary_edit_distance=2)

        self.sym_spell.load_dictionary(
            dictionary_path,
            term_index=0,
            count_index=1
        )

    def correct_word(self, word):

        suggestions = self.sym_spell.lookup(
            word,
            Verbosity.CLOSEST,
            max_edit_distance=2
        )

        if suggestions:
            return suggestions[0].term

        return word

    def correct_sentence(self, words):

        return [self.correct_word(w) for w in words]