import pandas as pd

data ={
    "Name" : ["Mahi", "Virat","Rohit" ,"Sachin","Jadeja", "Suresh Raina"],
    "Age" : [48, 38, 39, 52, 35, 40],
    "Matches":[87,54,40, 90, 60,70]
}

n = pd.DataFrame(data)
grouped = n.groupby(["Age","Name"])["Matches"].sum()
print(grouped) 