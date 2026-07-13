import pandas as pd
import numpy as np

rew_data = {
'Name': ['Ahmed', 'Mona', 'Ali', 'Sara', 'Omar', 'Laila', 'Ahmed', 'Nour'],
'Age': [25, np.nan, 30, 22, 200, 27, 25, '?'],
'Salary': [5000, 6000, 'not_available', 4500, 7000, 5200, 5000, 4800 ],
'Department': ['IT', 'HR', 'IT', np.nan, 'Finance', 'IT', 'IT', 'HR'],
'JoinDate': ['2022-01-10', '2021-03-15', '2020-07-01', '2022-05-20', '2019-11-11', 'wrong_date', '2022-01-10', '2021-09-09' ]
    }

df = pd.DataFrame(rew_data)
df.info()
print('--------------')
df.describe()
print ('-------------')

# حذف المتكرر 
df = df.drop_duplicates()
# df['Name'] = df['Name'].str.strip()

df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
#   متوسط الاعمار
df.loc[df['Age'] > 50, 'Age'] = df['Age'].median()
df['Age']= df['Age'].fillna((df['Age'].median()))
#   متوسط الاجور
df['Salary']= df['Salary'].fillna((df['Salary'].median()))


df['Department']= df['Department'].fillna((df['Department'].mode()[0]))
df['JoinDate']= pd.to_datetime(df['JoinDate'], errors='coerce')


print(df)
