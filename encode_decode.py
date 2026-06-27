import random

# Encode & Decode Methods.
class enCo_deCo:
    # -------------------------
    def survey_Age(self, y):
        if (0 < y < 120):
            return y
        else:
            return random.randint(1, 119)
    # ------
    def survey_Gender(self, y):
        if (y.lower()[0] == 'f'):
            return 'Female'
        elif (y.lower()[0] == 'm'):
            return 'Male'
        else:
            return 'Other'
    # ------
    def survey_Work_interference(self, y):
        if (y.lower()[:5] == 'often'):
            return 'Often'
        elif (y.lower()[:6] == 'rarely'):
            return 'Rarely'
        elif (y.lower()[:5] == 'never'):
            return 'Never'
        else:
            return 'Sometimes'
    # ------
    def survey_No_employees(self, y):
        if ((y.lower() == 'jun-25') or (y.lower() == '01-may')):
            return 'Not Applicable'
        elif (y == '26-100'):
            return '1 - 50'
        elif (y == '100-500'):
            return '51 - 200'
        elif (y == '500-1000'):
            return '201 - 1000'
        else:
            return y
    # ------
    def survey_Yes_No(self, y):
        if (y.lower()[0] == 'y'):
            return 'Yes'
        else:
            return 'No'
    # ------
    def survey_Ternery(self, y):
        if (y.lower()[0] == 'y'):
            return 'Yes'
        elif (y.lower()[0] == 'n'):
            return 'No'
        elif (y.lower()[:5] == 'don\'t'):
            return 'Don\'t Know'
        elif (y.lower()[:3] == 'not'):
            return 'Not Sure'
        elif (y.lower()[:3] == 'may'):
            return 'May Be'
        elif (y.lower()[:4] == 'some'):
            return 'Some Of Them'
    # ------
    def survey_Leave(self, y):
        if (y.lower()[:13] == 'somewhat easy'):
            return 'SomeWhat Easy'
        elif (y.lower()[:18] == 'somewhat difficult'):
            return 'SomeWhat Easy'
        elif (y.lower()[:5] == 'don\'t'):
            return 'Don\'t Know'
        elif (y.lower()[:9] == 'very easy'):
            return 'Very Easy'
        elif (y.lower()[:14] == 'very difficult'):
            return 'Very Difficult'
    # -------------------------   
    # -------------------------
    def encode_gender(self, x):
        if (x.lower() == 'female'):
            return 0
        elif (x.lower() == 'male'):
            return 1
        else:
            return 2
    # --------------  
    def decode_gender(self, x):
        if (x==0):
            return 'Female'
        elif (x==1):
            return 'Male'
        else:
            return 'Other'
    # ------------------------- 
    def encode_work_interface(self, x):
        if x.lower() == 'never':
            return 0
        elif x.lower() == 'rarely':
            return 1
        elif x.lower() == 'sometimes':
            return 2
        else:
            return 3
    # --------------
    def decode_work_interface(self, x):
        if x == 0:
            return 'Never'
        elif x == 1:
            return 'Rarely'
        elif x == 2:
            return 'Sometimes'
        else:
            return 'Often'
    # -------------------------    
    def encode_no_employees(self, x):
        if x.lower() == 'not applicable':
            return 0
        elif x.lower() == '1 - 50':
            return 1
        elif x.lower() == '51 - 200':
            return 2
        elif x.lower() == '201 - 1000':
            return 3
        else:
            return 4
    # --------------
    def decode_no_employees(self, x):
        if x == 0:
            return 'Not Applicable'
        elif x == 1:
            return '1 - 50'
        elif x == 2:
            return '51 - 200'
        elif x == 3:
            return '201 - 1000'
        else:
            return 'More than 1000'
    # -------------------------    
    def encode_binary(self, x):
        if x.lower() == 'yes':
            return 1
        else:
            return 0
    # --------------
    # Using these labels to decoding data -> family_history, remote_work, tech_company, obs_consequence.
    def decode_binary(self, x):
        if (x==1):
            return 'Yes'
        else:
            return 'No'
    # -------------------------    
    def encode_ternary(self, x):
        if x.lower() == 'yes':
            return 1
        elif x.lower() == 'no':
            return 0
        else:
            return 2
    # --------------
    # Using "Don't Know" in options -> benefits, wellness_program, seek_help, anonymity, mental_vs_physical.
    def decode_ternary001(self, x):
        if (x==1):
            return 'Yes'
        elif (x==0):
            return 'No'
        else:
            return 'Don\'t Know'
    # --------------
    # Using "May Be" in Options -> mental_health_consequence, phys_health_consequence, mental_health_interview, phys_health_interview.
    def decode_ternary002(self, x):
        if (x==1):
            return 'Yes'
        elif (x==0):
            return 'No'
        else:
            return 'May Be'
    # --------------
    # Using "Some Of Them" in Options -> coworkers, supervisor.
    def decode_ternary003(self, x):
        if (x==1):
            return 'Yes'
        elif (x==0):
            return 'No'
        else:
            return 'Some Of Them'
    # --------------
    # Using "Not Sure" in Options -> care_options.
    def decode_ternary004(self, x):
        if (x==1):
            return 'Yes'
        elif (x==0):
            return 'No'
        else:
            return 'Not Sure'
    # -------------------------    
    def encode_pentagon(self, x):
        if x.lower() == 'very easy':
            return 0
        elif x.lower() == 'somewhat easy':
            return 1
        elif x.lower() == 'don\'t know':
            return 2
        elif x.lower() == 'somewhat difficult':
            return 3
        else:
            return 4
    # --------------
    # Using these labels to decoding data -> leave.
    def decode_pentagon(self, x):
        if x == 0:
            return 'Very Easy'
        elif x == 1:
            return 'Somewhat Easy'
        elif x == 2:
            return 'Don\'t Know'
        elif x == 3:
            return 'Somewhat Difficult'
        else:
            return 'Very Difficult'
    # ------------------------- 



