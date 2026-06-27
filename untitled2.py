import pandas as pd

data=pd.read_csv('standard_dataset/survey_report_modified.csv', encoding='utf-8-sig')

# print(len(data))
# ll = [i for i in range(1, len(data))]
# print(len(data.index))
# print(ll)

# ls = ['Dj' if (1>2) else 'Rj' if (1>1) else 'Aba']
# print(ls)

print(data['no_employees'].unique())
print(data['no_employees'])
print(data.head)