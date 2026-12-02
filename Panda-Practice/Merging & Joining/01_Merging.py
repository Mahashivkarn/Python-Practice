#pd.merge(df1, df2, on='Coloumn_name', how='Type_of_join')
import pandas as pd

#Customer Dataframe
df_customers= pd.DataFrame({
    'CustomerId':[1,2,3],
    'Name':['Ramesh','Suresh','Monkesh'],
})

#Order DataFrame
df_orders= pd.DataFrame({
   'CustomerId':[1,2,4],
   'Orderamount':[250,450,350] 
})

#merge
df_merged =pd.merge(df_customers,df_orders, on='CustomerId', how='outer')
print('outer join')
print(df_merged
      )