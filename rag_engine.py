import pandas as pd

class RAGEngine:
    def __init__(self, df):
        self.df = df

    def ask(self, question):
        try:
            q = question.lower()

            # total customers
            if "total" in q and "customer" in q:
                return f"Total customers: {len(self.df)}"

            # age range
            if "age" in q and "between" in q:
                import re
                nums = list(map(int, re.findall(r'\d+', q)))
                if len(nums) >= 2:
                    count = self.df[
                        (self.df["Customer_Age"] >= nums[0]) &
                        (self.df["Customer_Age"] <= nums[1])
                    ].shape[0]
                    return f"{count} customers are aged between {nums[0]} and {nums[1]}"

            # gender count
            if "female" in q:
                return f"Female customers: {self.df[self.df['Customer_Gender']=='Female'].shape[0]}"

            if "male" in q:
                return f"Male customers: {self.df[self.df['Customer_Gender']=='Male'].shape[0]}"

            # region filter
            if "south" in q:
                return f"South region customers: {self.df[self.df['Region']=='South'].shape[0]}"

            # sales sum
            if "sales" in q and "total" in q:
                return f"Total sales: {self.df['Sales'].sum()}"

            return "Try asking about total customers, age ranges, gender, region, or sales."

        except Exception as e:
            return f"Error: {str(e)}"
