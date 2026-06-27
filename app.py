from flask import Flask, jsonify, request
from flask_cors import CORS
from model import *

app=Flask(__name__)
CORS(app)


@app.route('/', methods=['GET', 'POST']) # "POST" methods not allowed this route.
def check_server_status():
    return "Good job, Your flusk server is live."


@app.route('/postSurveyData', methods=['POST'])
def SurveyFormData():
    surveyData, analysisData = {}, []
    surveyData = request.get_json()
    # -----------------------------
    print(surveyData) 
    
    for key, value in surveyData.items() :
        if key != 'name' :
            analysisData.append(value)
    # ---------------
    print(analysisData)
    
    predictionData = data_processing(analysisData) # Searching via pandas query() method by given input values.
    
    print("--------------------------------------------------------------")
    if predictionData:
        print("Searching via pandas query() method value found in the dataset.")
    else:
        print(" The classifier.predict() method is called.")
        predictionData = (classifier.predict([analysisData])) # return a nd.array([ [e.g, 0 or 1] ]) data.
        # print(type(predictionData))
        # --------------------------------------------
        predictionData = predictionData.tolist() # converting the type() of nd.array([ ]) data to list data, doesn't the actual data.
        # print(type(predictionData))
    # ------------------------------------------------------
    # print(predictionData)
    
    user_data = surveyData # In surveyData, User data coming from the frontend-side survey form.
    user_data['treatment'] = predictionData[0]
    user_database(user_data) 
    
    if not surveyData: # Active when no data coming from the "/postSurveyData" route, mainly from the frontend survey page.
        return jsonify({'msg': predictionData}), 400  # responce code 400 - Bad request.
    return jsonify({'msg': predictionData}), 200  # By default status code is 200, so don't need to specify the 200 status code, responce code 200 - All ok.


if __name__ == "__main__":
    app.run(debug=True) 
