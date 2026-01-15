from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Receptionist is running"

if __name__ == "__main__":
    app.run()
from flask import request, jsonify

@app.route("/dialogflow", methods=["POST"])
def dialogflow_webhook():
    data = request.get_json(silent=True) or {}

    return jsonify({
        "fulfillmentText": "Thanks — I’ve got that."
    })
