#sorting data 
#stortind data in 1 colomn sort_values()
#df.sort_values(by='coloumn nmae', ascending = True/False, inplace = True)
import pandas as pd

data ={
    "Name" : ["Dhruv","Lala", "Manish"],
    "Age" : [20,20,21],
    "Salary":[1000000, 1200000 , 1100000]
}

n = pd.DataFrame(data)

n.sort_values(by='Salary', ascending = True, inplace = True)

print(n)