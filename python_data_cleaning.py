import pandas as pd
data ={
  "name":["Mukona","Thandi","Mukona","Sipho",None],
   "age":[25,30,25,28,22],
   "town":["Thohoyandou", "Polokwane","Thohoyandou","Giyani","Makhado",]
}

df = pd.DataFrame(data)
print("Before cleaning.")
print(df)

df = df.drop_duplicates()
df = df.dropna()

print("After cleaning.")
print(df)
