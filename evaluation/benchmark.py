import pandas as pd
from core.tokenizer import Tokenizer
from evaluation.metrics import Metrics


class Benchmark:

    def __init__(self, rapid_service, symspell_service):

        self.rapid = rapid_service
        self.symspell = symspell_service

    def run(self, dirty, clean):

        results = []

        for i in range(min(len(dirty), len(clean))):

            dirty_words = Tokenizer.tokenize(dirty[i])
            clean_words = Tokenizer.tokenize(clean[i])

            rapid_pred = self.rapid.correct_sentence(dirty_words)
            sym_pred = self.symspell.correct_sentence(dirty_words)

            rapid_acc = Metrics.accuracy(rapid_pred, clean_words)
            sym_acc = Metrics.accuracy(sym_pred, clean_words)

            print(f"Transcript {i}")
            print("RapidFuzz:", rapid_acc)
            print("SymSpell:", sym_acc)
            print()

            results.append({
                "transcript_id": i,
                "rapidfuzz_accuracy": rapid_acc,
                "symspell_accuracy": sym_acc
            })

        return pd.DataFrame(results)