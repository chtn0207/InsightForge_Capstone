import pandas as pd


class InsightForge:
    def __init__(self, df):
        self.df = df

    def summary(self):
        return self.df.describe()

    def sales_trend(self):
        if 'Date' in self.df.columns:
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            return self.df.groupby(self.df['Date'].dt.to_period('M')).sum(numeric_only=True)
        return "No Date column found"

    def product_analysis(self):
        if 'Product' in self.df.columns:
            return self.df.groupby('Product').sum(numeric_only=True)
        return "No Product column"

    def region_analysis(self):
        if 'Region' in self.df.columns:
            return self.df.groupby('Region').sum(numeric_only=True)
        return "No Region column"
