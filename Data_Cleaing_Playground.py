#  Project data cleaning playground

# load Libraries
import pandas as pd
import numpy as np


data = {
    "Topic": [
        "Machine Learning",
        "Deep Learning",
        "Neural Networks",
        "Natural Language Processing",
        "Computer Vision",
        "Reinforcement Learning",
        "AI Ethics",
        "Generative AI",
        "Large Language Models",
        "Data Preprocessing"
    ],
    "Description": [
        "A field of AI that enables systems to learn from data without explicit programming.",
        "A subset of machine learning using neural networks with many layers.",
        "Computational models inspired by the human brain used to recognize complex patterns.",
        "A field focused on enabling computers to understand and generate human language.",
        "AI techniques that allow computers to interpret and understand visual information.",
        "A paradigm where agents learn by taking actions in an environment to maximize reward.",
        "A branch of AI concerned with responsible use, fairness, privacy, and transparency.",
        "AI models that can generate text, images, audio, or synthetic data.",
        "Advanced models like GPT that understand and generate human-like language.",
        "The process of cleaning and preparing data before training AI models."
    ],
    "Year": [2012, 2015, 2010, None, 2016, 2013, None, 2022, 2023, 2011],
    "Difficulty": ["Medium", "High", "High", "Medium", "High", "High", None, "Medium", "Medium", "Low"]
}

df = pd.DataFrame(data)
# read 5 lines
df.head()
# missing values
df.isna().sum()

# Rename columns
df = df.rename(columns={
    "Topic": "AI_Topic",
    "Description": "AI_Description",
    "Year" : "Published_Year",
    "Difficulty": "Difficulty_Level",
})

# updeta missing values on Year
df["Published_Year"] = df["Published_Year"].fillna(df["Published_Year"].median())
df["Published_Year"] = df["Published_Year"].astype("int")
df["Published_Year"] = pd.to_datetime(df["Published_Year"], errors="coerce")

# number of characters
df["Description_length"] = df["AI_Description"].apply(len)

# updeta missing values on Difficulty
df["Difficulty_Level"] = df["Difficulty_Level"].fillna("unknow")

# Duplicated data
df.duplicated().sum()
df = df.drop_duplicates()

print(df.head())
print(df.info())
print(df.describe(include="all"))

