import pandas as pd


def survival_rate_by_gender(df):
    return df.groupby("Sex")["Survived"].mean()

def survival_rate_by_class(df):
    return df.groupby("Pclass")["Survived"].mean()

def survival_rate_by_age(df):
    return df.groupby("Survived")["Age"].mean()

def survival_rate_by_embarked(df):
    return df.groupby("Embarked")["Survived"].mean()

def survival_rate_by_family_size(df):
    return df.groupby("FamilySize")["Survived"].mean()