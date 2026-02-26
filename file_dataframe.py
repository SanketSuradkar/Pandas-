import pandas as pd

# df = pd.read_csv('data.csv')

# print(df) 
# print(df.to_string()) #this will print the entire dataframe without truncation

#  =================maxrows ===========

# import pandas as pd

# pd.options.display.max_rows = 9999

# df = pd.read_csv('data.csv')

# # print(pd.options.display.max_rows)
# print(df) 

#  =================viewing the data with the head() and the visualition  ===========

df = pd.read_csv('data.csv')
print(df.head(10))
print(df.tail(5)) # for the last no of rows 
print(df.info()) # return info about the dataframe 


# 