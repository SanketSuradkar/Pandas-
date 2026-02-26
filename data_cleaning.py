import pandas as pd 

#  removing the rows with missing data =============
# df = pd.read_csv("data.csv")

# new_df = df.dropna()

# print(new_df.to_string())

# filling the missing data with values ==========================

# df = pd.read_csv("data.csv")
# df.fillna(130, inplace = True)
# df.fillna({"Calories": 130}, inplace=True)

# print(df.to_string())

# ====== mean , median , mode ============
# df = pd.read_csv('data.csv')

# # x = df["Calories"].mean()
# x = df["Calories"].median()
# x = df["Calories"].mode()[0]

# df.fillna({"Calories": x}, inplace=True)

# print(df.to_string())

#  ======= correcting wrong format to the correct format =============

# df= pd.read_csv("data.csv")
# df['Date'] = pd.to_datetime(df['Date'], format='mixed')

# print(df.to_string())

# ========== replacing the wrong values =============

# df = pd.read_csv('data.csv')

# df.loc[7,'Duration'] = 45

# print(df.to_string())

# ========== discovering duplicates ===========     
# df = pd.read_csv('data.csv')
# print(df.duplicated())

# ========== removing duplicates ===========
df = pd.read_csv('data.csv')
df.drop_duplicates(inplace=True)

print(df.to_string())