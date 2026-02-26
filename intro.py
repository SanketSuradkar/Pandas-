import pandas as pd

# mydataset = {
#   'cars': ["BMW", "Volvo", "Ford"],
#   'passings': [3, 7, 2]
# }

# myvar = pd.DataFrame(mydataset)

# print(myvar)

# panda series  ====================

# a = [1, 7, 2]

# myvar = pd.Series(a)

# print(myvar)
# print(myvar[1])

# With the index argument, you can name your own labels.========

# a = [1, 7, 2]
# myvar = pd.Series(a, index = ["x", "y", "z"])

# print(myvar)
# print(myvar["y"])   

#  creatin the keys/values in the series ============

# a = {"Name": "Johan", "Age": 22, "Country" : "India"}

# myvar = pd.Series(a)
# print(myvar)

# ========================= Data Frames ========================
# data = {
#   "calories": [420, 380, 390],
#   "duration": [50, 40, 45]
# }
# myvar = pd.DataFrame( data )
# print(myvar)
# print(myvar.loc[1])
# print(myvar.loc[[0, 1]])

# ========== Indexing Datasets ======================== insted of normal numbering this is uesed

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}
myvar = pd.DataFrame( data , index = ["day1", "day2", "day3"])
print(myvar)


