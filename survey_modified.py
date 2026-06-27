import pandas as pd
from encode_decode import enCo_deCo

ed = enCo_deCo()

data=pd.read_csv('standard_dataset/survey_report.csv', encoding='utf-8-sig') # The standard dataset in the 2014 year survey report.

data=data.drop(["Timestamp","Country","state", "self_employed", "comments"], axis='columns')

treat=data.pop('treatment') # Remove the whole 'treatment' col and then returns the removed 'treatment' col as a Pandas Series object.
data['treatment']=treat # Add the 'treatment' column at the last column position.

# print(data.isna().sum()) # Before the [ fillna('No') , fillna('Sometimes') ] method's applying.

# print(data['work_interfere'].unique())
# ------------------------------------
data['work_interfere'] = data.work_interfere.fillna('Sometimes')
# ------------------------------------
# print(data['work_interfere'].unique())

# print(data.isna().sum()) # It shows all columns under how many 'nan' values are there, and showing them in consists of total.

# -----------------------------------------------------------------------------------------
# In pandas apply() method allow to the users to pass a function and apply it on every single value of the Pandas series.
data['Age'] = data.Age.apply(ed.survey_Age)
data['Gender'] = data.Gender.apply(ed.survey_Gender) 
data['family_history'] = data.family_history.apply(ed.survey_Yes_No)
data['work_interfere'] = data.work_interfere.apply(ed.survey_Work_interference)
data['no_employees'] = data.no_employees.apply(ed.survey_No_employees)
data['remote_work'] = data.remote_work.apply(ed.survey_Yes_No)
data['tech_company'] = data.tech_company.apply(ed.survey_Yes_No)
data['benefits'] = data.benefits.apply(ed.survey_Ternery)
data['care_options'] = data.care_options.apply(ed.survey_Ternery)
data['wellness_program'] = data.wellness_program.apply(ed.survey_Ternery)
data['seek_help'] = data.seek_help.apply(ed.survey_Ternery)
data['anonymity'] = data.anonymity.apply(ed.survey_Ternery)
data['leave'] = data.leave.apply(ed.survey_Leave)
data['mental_health_consequence'] = data.mental_health_consequence.apply(ed.survey_Ternery)
data['phys_health_consequence'] = data.phys_health_consequence.apply(ed.survey_Ternery)
data['coworkers'] = data.coworkers.apply(ed.survey_Ternery)
data['supervisor'] = data.supervisor.apply(ed.survey_Ternery)
data['mental_health_interview'] = data.mental_health_interview.apply(ed.survey_Ternery)
data['phys_health_interview'] = data.phys_health_interview.apply(ed.survey_Ternery)
data['mental_vs_physical'] = data.mental_vs_physical.apply(ed.survey_Ternery)
data['obs_consequence'] = data.obs_consequence.apply(ed.survey_Yes_No)
data['treatment'] = data.treatment.apply(ed.survey_Yes_No) # treatment column.
# -----------------------------------------------------------------------------------------

# print(data.head(15)) # By-default [ head() ] returns 5 rows from the top, by passing value in [ head() ] it can be customizable returing rows.
# print(list(data.columns))

# Reference link - https://www.w3schools.com/python/pandas/ref_df_insert.asp
data.insert(0, "Sr_no", [i+1 for i in range(len(data.index))]) # insert "Sr no." column at 0 index .
# print(len(data.index))

data.to_csv('standard_dataset\survey_report_modified.csv', encoding = 'utf-8-sig', index=False) # Save the numerial form of csv file after the all data manupulated and modifying.
















