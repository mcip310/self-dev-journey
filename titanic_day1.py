import pandas as pd
# Using Pandas

titanic = pd.read_csv("/kaggle/input/titanic/titanic/train.csv")
# Read in csv file, remember quotes

titanic.shape
# Shape of the table, 891 rows, 12 columns

b = titanic.head()
# First 5 rows, needs the parenthesis to be able to see 
# Survival: 1 = yes 0 = no
# Pclass: 1 = upper 2 = middle 3 = low

len(titanic)
# Number of people on the titanic

a = titanic.loc[titanic.Survived == 1]
# Finds all the alive passengers

male_passengers = titanic.loc[titanic.Sex == 'male']

male_passengers.to_csv("male_passengers.csv")

# Takes only male passengers and converts it to a csv file
female_passengers = titanic.loc[titanic.Sex == 'female']

male_passengers.to_csv("female_passengers.csv")

# Takes only female passengers and converts it to a csv file
