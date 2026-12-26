class CovidStats:
    """Holds the COVID table and answers questions about it."""

    def __init__(self, df):
        self.df = df

    def total(self, column):
        return int(self.df[column].sum())

    def top_country(self, column):
        row = self.df[column].idxmax()
        return self.df.loc[row, "country"]