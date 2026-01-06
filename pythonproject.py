import pandas as pd

data = pd.read_csv("D:\\DESKTOP-D\\New folder\\Resumes\\WILA\\country_wise_latest.csv")

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)

print(data)
