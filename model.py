import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from encode_decode import enCo_deCo

ed = enCo_deCo()

data=pd.read_csv('standard_dataset/survey_report_numerical.csv', encoding='utf-8-sig') # Modified dataset contents only numerial values.

def data_processing(user_data):
    df = data.copy()
    # --------------------------------------------------------------
    # Reference 1 - https://www.geeksforgeeks.org/pandas-query-method/
    # Reference 2 - https://stackoverflow.com/questions/29219011/selecting-rows-based-on-multiple-column-values-in-pandas-dataframe
    # Reference 3 - https://www.geeksforgeeks.org/how-to-select-rows-from-a-dataframe-based-on-column-values/
    df.query(
    f"Age == {user_data[0]} and Gender == {user_data[1]} and family_history == {user_data[2]} and " 
    f"work_interfere == {user_data[3]} and no_employees == {user_data[4]} and remote_work == {user_data[5]}"
    f" and tech_company == {user_data[6]} and benefits == {user_data[7]} and care_options == {user_data[8]}"
    f" and wellness_program == {user_data[9]} and seek_help == {user_data[10]} and anonymity == {user_data[11]}"
    f" and leave == {user_data[12]} and mental_health_consequence == {user_data[13]} and phys_health_consequence"
    f" == {user_data[14]} and coworkers == {user_data[15]} and supervisor == {user_data[16]} and "
    f"mental_health_interview == {user_data[17]} and phys_health_interview == {user_data[18]} and "
    f"mental_vs_physical == {user_data[19]} and obs_consequence == {user_data[20]}", inplace=True) # This is more preferable.
    #                             OR ,..
    # df = df[((df['Age'] == user_data[0]) & (df['Gender'] == user_data[1]) & (df['family_history'] == user_data[2]) & so on..)]
    # --------------------------------------------------------------
    # print(df) 
    # print(type(df)) # Type - [ 'pandas.core.frame.DataFrame' ]
    
    result = df['treatment'].values # Returns a nd.array([ ]) type data.
    result = result.tolist() # Convert nd.array([ ]) to list.
    return result
# ------------------------------------------------------------------
# x2 =data_processing([37,0,0,3,0,0,1,1,0,0,1,1,1,0,0,2,1,0,2,1,0]) # return [1].
# print(x2) # ?


def user_database(user_data):
    dict1 = user_data.copy()
    # ----------------------
    dict1['gender'] = ed.decode_gender(user_data['gender'])
    dict1['family_history'] = ed.decode_binary(user_data['family_history'])
    dict1['work_interfere'] = ed.decode_work_interface(user_data['work_interfere'])
    dict1['no_employees'] = ed.decode_no_employees(user_data['no_employees'])
    dict1['remote_work'] = ed.decode_binary(user_data['remote_work'])
    dict1['tech_company'] = ed.decode_binary(user_data['tech_company'])
    dict1['benefits'] = ed.decode_ternary001(user_data['benefits'])
    dict1['care_options'] = ed.decode_ternary004(user_data['care_options'])
    dict1['wellness_program'] = ed.decode_ternary001(user_data['wellness_program'])
    dict1['seek_help'] = ed.decode_ternary001(user_data['seek_help'])
    dict1['anonymity'] = ed.decode_ternary001(user_data['anonymity'])
    dict1['leave'] = ed.decode_pentagon(user_data['leave'])
    dict1['mental_health_consequence'] = ed.decode_ternary002(user_data['mental_health_consequence'])
    dict1['phys_health_consequence'] = ed.decode_ternary002(user_data['phys_health_consequence'])
    dict1['coworkers'] = ed.decode_ternary003(user_data['coworkers'])
    dict1['supervisor'] = ed.decode_ternary003(user_data['supervisor'])
    dict1['mental_health_interview'] = ed.decode_ternary002(user_data['mental_health_interview'])
    dict1['phys_health_interview'] = ed.decode_ternary002(user_data['phys_health_interview'])
    dict1['mental_vs_physical'] = ed.decode_ternary001(user_data['mental_vs_physical'])
    dict1['obs_consequence'] = ed.decode_binary(user_data['obs_consequence'])
    # ----------------------
    # print(dict1)
    user_database_csv = pd.read_csv('standard_dataset/user_database.csv', encoding='utf-8-sig')
    # print(user_database_csv)
    # --------------------------------------------------------------
    query_String = (f"(Name == \"{dict1['name']}\") and (Age == {dict1['age']}) and (Gender == \"{dict1['gender']}\") and (family_history == \"{dict1['family_history']}\") "
                    f"and (work_interfere == \"{dict1['work_interfere']}\") and (no_employees == \"{dict1['no_employees']}\") and (remote_work == \"{dict1['remote_work']}\") "
                    f"and (tech_company == \"{dict1['tech_company']}\") and (benefits == \"{dict1['benefits']}\") and (care_options == \"{dict1['care_options']}\") and "
                    f"(wellness_program == \"{dict1['wellness_program']}\") and (seek_help == \"{dict1['seek_help']}\") and (anonymity == \"{dict1['anonymity']}\") "
                    f"and (leave == \"{dict1['leave']}\") and (mental_health_consequence == \"{dict1['mental_health_consequence']}\") and (phys_health_consequence == \"{dict1['phys_health_consequence']}\")"
                    f" and (coworkers == \"{dict1['coworkers']}\") and (supervisor == \"{dict1['supervisor']}\") and (mental_health_interview == \"{dict1['mental_health_interview']}\") "
                    f"and (phys_health_interview == \"{dict1['phys_health_interview']}\") and (mental_vs_physical == \"{dict1['mental_vs_physical']}\") and "
                    f"(obs_consequence == \"{dict1['obs_consequence']}\")")
    # ---------------------------------------------------------------------
    # print(query_String)
    data_repetition = user_database_csv.query(query_String, inplace=False)
    # print(data_repetition)
    # print(data_repetition.empty)
    # --------------------------------------------------------------
    sr_no = (user_database_csv['Sr_no'].max() + 1) if not (user_database_csv.empty) else 1
    # --------------------------------------------------------------
    # "data_repetition.empty" returns 'True' when no "data repetition" pandas.DataFrame is empty; after query() method invoked, otherwise returns False.
    if (data_repetition.empty):
        print("-------------------------------------------------")
        print("User input data successfully stored our Database.")
        print("-------------------------------------------------")
        append_user_input_data = {
            'Sr_no' : sr_no, 'Name': user_data['name'], 'Age': user_data['age'], 'Gender': ed.decode_gender(user_data['gender']),
            'family_history': ed.decode_binary(user_data['family_history']), 'work_interfere': ed.decode_work_interface(user_data['work_interfere']),
            'no_employees': ed.decode_no_employees(user_data['no_employees']), 'remote_work': ed.decode_binary(user_data['remote_work']), 
            'tech_company': ed.decode_binary(user_data['tech_company']), 'benefits': ed.decode_ternary001(user_data['benefits']), 'care_options': ed.decode_ternary004(user_data['care_options']), 
            'wellness_program': ed.decode_ternary001(user_data['wellness_program']), 'seek_help': ed.decode_ternary001(user_data['seek_help']), 
            'anonymity': ed.decode_ternary001(user_data['anonymity']), 'leave': ed.decode_pentagon(user_data['leave']), 'mental_health_consequence': ed.decode_ternary002(user_data['mental_health_consequence']), 
            'phys_health_consequence': ed.decode_ternary002(user_data['phys_health_consequence']), 'coworkers': ed.decode_ternary003(user_data['coworkers']), 
            'supervisor': ed.decode_ternary003(user_data['supervisor']), 'mental_health_interview': ed.decode_ternary002(user_data['mental_health_interview']), 
            'phys_health_interview': ed.decode_ternary002(user_data['phys_health_interview']), 'mental_vs_physical': ed.decode_ternary001(user_data['mental_vs_physical']), 
            'obs_consequence': ed.decode_binary(user_data['obs_consequence']), 'treatment': ed.decode_binary(user_data['treatment'])
        }
        # --------------------------------------------------------------
        df = pd.DataFrame([append_user_input_data], index=[0])
        df.to_csv('standard_dataset/user_database.csv', mode='a', header=False, index=False)
    else:
        print("--------------------------------------------------------------")
        print("! ! ! Alert ! ! !\nSame data found in the Database.")
        print("Due to Data Redundency, User's current input data won't be saved.")
        print("--------------------------------------------------------------")
# ------------------------------------------------------------------
# user_database({
#     'name': 'Siddhartha', 'age': 19, 'gender': 1, 'family_history': 0, 'work_interfere': 2, 'no_employees': 2,
#     'remote_work': 1, 'tech_company': 0, 'benefits': 0, 'care_options': 2, 'wellness_program': 0, 'seek_help': 0, 
#     'anonymity': 1, 'leave': 3, 'mental_health_consequence': 1, 'phys_health_consequence': 0, 'coworkers': 1, 
#     'supervisor': 2, 'mental_health_interview': 2, 'phys_health_interview': 1, 'mental_vs_physical': 1, 'obs_consequence': 0, 
#     'treatment': 1
# }) 


X=data.iloc[:,1:-1].values # reference - https://stackoverflow.com/questions/57872755/what-is-1-in-python
# print(X)

Y=data.iloc[:,-1].values # reference - https://stackoverflow.com/questions/57872755/what-is-1-in-python
# print(Y)
 
x_train, x_test, y_train, y_test= train_test_split(X, Y, test_size=0.4, random_state=0)
# print(y_train)    
st_x= StandardScaler()    
x_train= st_x.fit_transform(x_train)    
x_test= st_x.transform(x_test)

# print(x_train)
# print(x_test)
# -------------
# print(y_train)
# print(y_test)

classifier = LogisticRegression()  
classifier.fit(x_train, y_train)

y_pred = classifier.predict(x_test) 
# print(y_pred)

# print(round(classifier.score(x_test, y_test), 5)) # score method of classifiers.

# print(round(accuracy_score(y_test, y_pred), 5))

# print(classification_report(y_test, y_pred))


# -----------------------------------------------------------------------
# print(classifier.predict([[39,1,0,0,0,0,1,1,1,1,1,1,0,0,0,1,1,0,0,1,0]]))

# print(classifier.predict([[39,0,0,0,2,0,1,1,1,0,1,2,2,1,0,2,2,0,2,0,1]]))

# print(classifier.predict([[23,0,0,0,0,0,0,0,1,0,0,2,4,3,2,0,0,1,2,0,1]]))
# -----------------------------------------------------------------------
