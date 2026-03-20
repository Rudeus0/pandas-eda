from analysis import survival_rate_by_gender, survival_rate_by_class, survival_rate_by_age, survival_rate_by_embarked, survival_rate_by_family_size
from data_loader import load_data
import os

print("Current working directory:", os.getcwd())

df = load_data("data/raw/titanic.csv")

print(df.head(10))

print("\nsurvival rate by gender")
print(survival_rate_by_gender(df))

print("\nsurvival rate by class")
print(survival_rate_by_class(df))

print("\nsurvival rate by age")
print(survival_rate_by_age(df))

print("\nsurvival rate by embarked")
print(survival_rate_by_embarked(df))

df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

print("\nsurvival rate by family size")
print(survival_rate_by_family_size(df))


df = df.drop(columns=["Cabin"])

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

print(df.isnull().sum())