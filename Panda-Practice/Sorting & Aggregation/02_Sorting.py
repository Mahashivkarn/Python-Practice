import pandas as pd

data ={
    "Name" : ["Mahi", "Virat","Rohit"],
    "Age" : [48, 38, 39],
    "Networth":[ 1500000000, 1250000000 , 100000000]
}

n = pd.DataFrame(data)


n.sort_values(by=["Age", "Networth"],ascending= [True, True], inplace =True)

print(n)