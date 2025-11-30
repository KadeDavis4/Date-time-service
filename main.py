from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)


#function returns current time in HH:MM:SS format
@app.route('/time', methods=['GET'])
def time():

    time = datetime.now().time()

    # Formatting time to HH:MM:SS
    hours = time.hour
    minutes = time.minute
    seconds = int(time.second)
    time = f"{hours:02}:{minutes:02}:{seconds:02}"

    # Returning the formatted time as JSON
    return jsonify({"time": str(time)})



#function returns current date in YYYY-MM-DD format
@app.route('/date', methods=['GET'])
def date():
    date = datetime.now().date()
    return jsonify({"date": str(date)})


#run program on port 5008
app.run(port=5008)
