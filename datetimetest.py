from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/time', methods=['GET'])
def call_time():
    response = requests.get('http://localhost:5008/time')
    return jsonify(response.json())

@app.route('/date', methods=['GET'])
def call_date():
    response = requests.get('http://localhost:5008/date')
    return jsonify(response.json())



print("Testing /time endpoint:")
time_response = requests.get('http://localhost:5008/time').json()
print(time_response)

print("Testing /date endpoint:")
date_response = requests.get('http://localhost:5008/date').json()
print(date_response)