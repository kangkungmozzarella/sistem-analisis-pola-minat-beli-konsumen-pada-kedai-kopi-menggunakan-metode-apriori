
from flask import Flask, render_template, request, jsonify
import json
import pickle
import pandas as pd

app = Flask(__name__)

# Load data package
with open('flask_components/flask_data_package.json', 'r', encoding='utf-8') as f:
    data_package = json.load(f)

# Load prediction functions
with open('flask_components/models/prediction_functions.pkl', 'rb') as f:
    prediction_functions = pickle.load(f)

@app.route('/')
def dashboard():
    return render_template('dashboard.html', data=data_package)

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        basket = request.json.get('basket', [])
        recommendations = prediction_functions['predict_products'](basket)
        return jsonify(recommendations)
    return render_template('predict.html')

@app.route('/api/data')
def api_data():
    return jsonify(data_package)

if __name__ == '__main__':
    app.run(debug=True)
