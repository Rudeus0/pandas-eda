import pandas as pd


def survival_rate_by_gender(df):
    return df.groupby("Sex")["Survived"].mean()

def survival_rate_by_class(df):
    return df.groupby("Pclass")["Survived"].mean()

def survival_rate_by_age(df):
    # cut age into bins: child, teen, adult, senior
    df = df.copy()
    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins = [0, 12, 18, 35, 60, 100],
        labels= ["Child", "Teen", "Young Adult", "Adult", "senior"]
    )
    return df.groupby("AgeGroup", observed= True)["Survived"].mean()

def survival_rate_by_embarked(df):
    return df.groupby("Embarked")["Survived"].mean()

def survival_rate_by_family_size(df):
    return df.groupby("FamilySize")["Survived"].mean()