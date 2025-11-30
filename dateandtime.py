from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)


@app.route('/time', methods=['GET'])
def time():
    time = datetime.now().time()
    hours = time.hour
    minutes = time.minute
    seconds = int(time.second)
    time = f"{hours:02}:{minutes:02}:{seconds:02}"
    return jsonify({"time": str(time)})


@app.route('/date', methods=['GET'])
def date():
    date = datetime.now().date()
    return jsonify({"date": str(date)})


app.run(port=5008)