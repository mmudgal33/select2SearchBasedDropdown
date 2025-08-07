# -*- coding: utf-8 -*-
"""
Created on Wed Aug  6 23:01:43 2025

@author: Radha Sharma
"""

# ctrl + 1 for comment multiple lines
# f9 to run selected lines
import numpy as np


# train=pd.read_csv('D:\mohit gate\edvancer python\project 1\Consumer_Complaints_train.csv')

# dataframe1 = pd.read_excel('book2.xlsx')



#import pandas as pd
import pandas as pd

# Read all sheets from the Excel file into a dictionary
all_sheets = pd.read_excel('India Data Zonewise.xlsx', sheet_name=None, engine='openpyxl')

# Access individual sheets by name
O_IND_UT_NE = all_sheets['O_IND_UT_NE']
N_IND_NS = all_sheets['N_IND_NS']
E_IND_ES = all_sheets['E_IND_ES']
W_IND_WS = all_sheets['W_IND_WS']
S_IND_SS = all_sheets['S_IND_SS']

# Print the contents of a specific sheet
print(S_IND_SS)

E_IND_ES_8 = E_IND_ES[:7]
del E_IND_ES_8

O_IND_UT_NE.columns
N_IND_NS.columns
E_IND_ES.columns
W_IND_WS.columns
S_IND_SS.columns


O_IND_UT_NE_f8c = O_IND_UT_NE.iloc[:, :8]
N_IND_NS_f8c = N_IND_NS.iloc[:, :8]
E_IND_ES_f8c = E_IND_ES.iloc[:, :8]
W_IND_WS_f8c = W_IND_WS.iloc[:, :8]
S_IND_SS_f8c = S_IND_SS.iloc[:, :8]

df_names = [O_IND_UT_NE_f8c, N_IND_NS_f8c, E_IND_ES_f8c, W_IND_WS_f8c, S_IND_SS_f8c]

df_join=pd.concat(df_names ,axis=0);
del df_join

df_join.to_csv('D:\Merge_All.csv')

df_join.to_json('Merge_All.json', orient='records')

# train=pd.read_csv(r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\Merge_All.json')

list(zip(train.columns,train.dtypes,train.nunique(),train.isnull().sum()))

# [('Earth', dtype('O'), 532241, 104149),
#  ('Global', dtype('O'), 1, 15712),
#  ('Public', dtype('O'), 620677, 15712),
#  ('Zone', dtype('O'), 8, 15712),
#  ('State', dtype('O'), 37, 15712),
#  ('District', dtype('O'), 630, 15712),
#  ('Tehsil', dtype('O'), 5666, 15712),
#  ('Village', dtype('O'), 438928, 15713)]


file=r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\Merge_All.csv'
train=pd.read_csv(file)
# train=pd.read_json(file)

for col in train.select_dtypes(['object']).columns:
    print('summary for:'+col)
    print(train[col].value_counts())
    print('--------------')


# 'Earth', 'Global', 'Public', 'Zone', 'State', 'District', 'Tehsil', 'Village'

data = train['State'].value_counts()
data.to_csv(r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\State_All.csv')

file=r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\Village_All.csv'
vilages=pd.read_csv(file)

villages = vilages['Village']

villages.to_csv(r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\Village_All.txt')



file=r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\Village_All.csv'
village=pd.read_csv(file)

village_edit=village['newV']
village.columns

village_edit.head()

x = village_edit.to_string()
village_edit.to_csv(r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\village_edit_All.csv')


file = open("village_edit_All.txt", "w")
file.write(x)
file.close()


pd.concat([df1,df2],axis=0)


for col in ['Village']:
    # village_edit[col]=village_edit[col].str.replace('  ','",')
    village[col]=village[col].str.strip()


village['dc'] = '",'
village['oc'] = '"'
village['newV'] = village['oc'] + village['Village'] + village['dc']

del village_edit



##############################################################################



file=r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\Tehsil_All.csv'
Tehsil=pd.read_csv(file)
Tehsil.columns

village_edit=village['newV']


village_edit.head()

x = village_edit.to_string()
Tehsil.to_csv(r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\Tehsil_edit_All.csv')


# file = open("village_edit_All.txt", "w")
# file.write(x)
# file.close()


# pd.concat([df1,df2],axis=0)


for col in ['Tehsil']:
    # village_edit[col]=village_edit[col].str.replace('  ','",')
    Tehsil[col]=Tehsil[col].str.strip()


Tehsil['dc'] = '",'
Tehsil['oc'] = '"'
Tehsil['newV'] = Tehsil['oc'] + Tehsil['Tehsil'] + Tehsil['dc']







##############################################################################

file=r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\District_All.csv'
District=pd.read_csv(file)
District.columns




for col in ['District']:
    # village_edit[col]=village_edit[col].str.replace('  ','",')
    District[col]=District[col].str.strip()


District['dc'] = '",'
District['oc'] = '"'
District['newV'] = District['oc'] + District['District'] + District['dc']


District.to_csv(r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\District_edit_All.csv')





#############################################################################

file=r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\State_All.csv'
State=pd.read_csv(file)
State.columns




for col in ['State']:
    # village_edit[col]=village_edit[col].str.replace('  ','",')
    State[col]=State[col].str.strip()


State['dc'] = '",'
State['oc'] = '"'
State['newV'] = State['oc'] + State['State'] + State['dc']


State.to_csv(r'D:\finacusjobhackathon\Almabetter\AlmabetterWeb3\LearningNeverEndsWB\SendingMohit\State_edit_All.csv')

























##############################################################################

# Index(['Earth', 'Global', 'Public', 'Zone', 'State', 'District', 'Tehsil',
#        'Village', '#Members', 'A/c Balance', 'Unnamed: 10', 'Village.1'],
#       dtype='object')


# Index(['Earth', 'Global', 'Public', 'Zone', 'State', 'District', 'Tehsil',
#        'Village'],
#       dtype='object')


# Index(['Earth', 'Global', 'Public', 'Zone', 'State', 'District', 'Tehsil',
#        'Village', 'Unnamed: 8', 'Unnamed: 9', 'Unnamed: 10', 'Unnamed: 11'],
#       dtype='object')

# Index(['Earth', 'Global', 'Public', 'Zone', 'State', 'District', 'Tehsil',
#        'Village', 'Unnamed: 8', 'Unnamed: 9', 'Unnamed: 10', 'Unnamed: 11'],
#       dtype='object')


# Index(['Earth', 'Global', 'Public', 'Zone', 'State', 'District', 'Tehsil',
#        'Village', 'Unnamed: 8', 'Unnamed: 9', 'Unnamed: 10'],
#       dtype='object')





# import pandas as pd
# d = pd.DataFrame({
#     "id": [7058, 7059, 7072, 7054],
#     "name": ['sravan', 'jyothika', 'harsha', 'ramya'],
#     "subjects": ['java', 'python', 'html/php', 'php/js']
# }
# )
# print(d.iloc[:, 0])
# print("--------------")
# print(d.iloc[:, :1])


# Tutorial 11- Working With Python Pandas Json In Hindi- Part 3
