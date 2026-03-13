from core.loader import TranscriptLoader
from core.dictionary_builder import DictionaryBuilder
from core.tokenizer import Tokenizer

from services.rapidfuzz_service import RapidFuzzService
from services.symspell_service import SymSpellService

from evaluation.benchmark import Benchmark


def main():

    loader = TranscriptLoader("data/transcripts.xlsx")

    dirty = loader.load_dirty()
    clean = loader.load_clean()

    print("Dictionary oluşturuluyor...")

    DictionaryBuilder.build(clean, "data/dictionary.txt")

    dictionary = set()

    for text in clean:

        dictionary.update(Tokenizer.tokenize(text))

    dictionary = list(dictionary)

    rapid = RapidFuzzService(dictionary)

    symspell = SymSpellService("data/dictionary.txt")

    benchmark = Benchmark(rapid, symspell)

    results = benchmark.run(dirty, clean)

    print("\nOrtalama sonuçlar:")

    print("RapidFuzz:", results["rapidfuzz_accuracy"].mean())
    print("SymSpell:", results["symspell_accuracy"].mean())

    results.to_excel("benchmark_results.xlsx", index=False)

    print("\nSonuçlar benchmark_results.xlsx dosyasına kaydedildi.")


if __name__ == "__main__":
    main()