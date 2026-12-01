#df["Coloumn Name"].mean()
#df["Coloumn Name"].sum()
#df["Coloumn Name"].min()
#df["Coloumn Name"].max()

import pandas as pd

data ={
    "Name" : ["Mahi", "Virat","Rohit"],
    "Age" : [48, 38, 39],
    "Networth":[ 1500000000, 1250000000 , 100000000]
}

n = pd.DataFrame(data)


avg_salary = n["Age"].mean()
print(avg_salary)
avg_salary = n["Networth"].mean()
print(avg_salary)
avg_salary = n["Age"].sum()
print(avg_salary)
avg_salary = n["Networth"].sum()
print(avg_salary)
avg_salary = n["Age"].min()
print(avg_salary)
avg_salary = n["Networth"].max()
print(avg_salary)