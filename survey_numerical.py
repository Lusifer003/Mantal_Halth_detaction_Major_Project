import pandas as pd
from encode_decode import enCo_deCo

ed = enCo_deCo()

data=pd.read_csv('standard_dataset/survey_report_modified.csv', encoding='utf-8-sig') # The standard dataset in the 2014 year survey report.

# -----------------------------------------------------------------------------------------
# In pandas apply() method allow to the users to pass a function and apply it on every single value of the Pandas series.
data['Gender'] = data.Gender.apply(ed.encode_gender) 
data['family_history'] = data.family_history.apply(ed.encode_binary)
data['work_interfere'] = data.work_interfere.apply(ed.encode_work_interface)
data['no_employees'] = data.no_employees.apply(ed.encode_no_employees)
data['remote_work'] = data.remote_work.apply(ed.encode_binary)
data['tech_company'] = data.tech_company.apply(ed.encode_binary)
data['benefits'] = data.benefits.apply(ed.encode_ternary)
data['care_options'] = data.care_options.apply(ed.encode_ternary)
data['wellness_program'] = data.wellness_program.apply(ed.encode_ternary)
data['seek_help'] = data.seek_help.apply(ed.encode_ternary)
data['anonymity'] = data.anonymity.apply(ed.encode_ternary)
data['leave'] = data.leave.apply(ed.encode_pentagon)
data['mental_health_consequence'] = data.mental_health_consequence.apply(ed.encode_ternary)
data['phys_health_consequence'] = data.phys_health_consequence.apply(ed.encode_ternary)
data['coworkers'] = data.coworkers.apply(ed.encode_ternary)
data['supervisor'] = data.supervisor.apply(ed.encode_ternary)
data['mental_health_interview'] = data.mental_health_interview.apply(ed.encode_ternary)
data['phys_health_interview'] = data.phys_health_interview.apply(ed.encode_ternary)
data['mental_vs_physical'] = data.mental_vs_physical.apply(ed.encode_ternary)
data['obs_consequence'] = data.obs_consequence.apply(ed.encode_binary)
data['treatment'] = data.treatment.apply(ed.encode_binary) # treatment column.
# -----------------------------------------------------------------------------------------

# print(data.head(15)) # By-default [ head() ] returns 5 rows from the top, by passing value in [ head() ] it can be customizable returing rows.
# print(list(data.columns))

data.to_csv('standard_dataset\survey_report_numerical.csv', encoding = 'utf-8-sig', index=False) # Save the numerial form of csv file after the all data manupulated and modifying.



