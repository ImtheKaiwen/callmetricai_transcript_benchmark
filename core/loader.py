import pandas as pd


class TranscriptLoader:

    def __init__(self, path):
        self.path = path

    def load_dirty(self):

        df = pd.read_excel(self.path, sheet_name="KirliTranskript")

        return df["GÖRÜŞMELER"].dropna().tolist()

    def load_clean(self):

        df = pd.read_excel(self.path, sheet_name="TemizTranskript")

        return df["GÖRÜŞMELER"].dropna().tolist()