import pandas as pd

class DataExt:

    def __init__(self, file_path:str):
        self.file_path = file_path

    def fetch_txt(self, seprator:str=","):
        # logic
        df = pd.read_csv(self.file_path, sep = seprator)
        print(df.head())
        print("\n")

    def fetch_json(self):
        df = pd.read_json(self.file_path)
        print(df.head())
        print("\n")

    def fetch_parquet(self):
        df = pd.read_parquet(self.file_path)
        print(df.head())


obj = DataExt("Chapter-1_OOP/orders.tsv")
obj.fetch_txt("\t")

obj = DataExt("Chapter-1_OOP/orders.csv")
obj.fetch_txt(",")

obj = DataExt("Chapter-1_OOP/orders.parquet")
obj.fetch_parquet()