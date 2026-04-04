import pandas as pd

# foods = pd.Series(["bacon", "sausage", "ham", "tuna", "eggs", "avocado"])
# meal = pd.Series(["breakfast", "breakfast", "lunch", "lunch", "breakfast", "lunch"])
# meal_data = pd.DataFrame({"Food": foods, "Meal": meal})

df = pd.read_csv("./PythonPractice.csv")

# Shows what datatype each column contains
# print(df.dtypes)

# Gives a quick statistical overview of the numerical columns.
# print(df.describe())

# Shows a handful of useful information about a DataFrame such as:
# - How many entries (rows) there are
# - Whether there are missing values (if a columns non-null value is less than the number of entries, it has missing values)
# - The datatypes of each column
# print(df.info())

# Shows all the columns of a DataFrame
# print(df.columns)

# Shows the values in a DataFrame's index (the column on the far left)
# print(df.index)

# Displays the first n rows of a DataFrame
# print(df.head(n3))

# Displays the last n rows of a DataFrame
# print(df.tail(3))

# Takes an integer or label as input. And it chooses from your Series or DataFrame whichever index matches the number
# print(df.loc[1])

# Takes an integer or label as input. And it chooses the exact item from your Series or DataFrame whichever index matches the number
# print(df.iloc[1])

# Selects a particular column based on a particular column name
# print(df["Food"])

# Selects a particular item from a particular column based on a boolean condition
# print(df[df["Food"] == "bacon"])

# View two different columns together and compare them.
# print(df.crosstab(df["Meal"], df["Food"]))

# If you want to compare more columns in the context of another column, you can use .groupby()