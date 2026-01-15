from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "AI Receptionist is running", 200

@app.route("/dialogflow", methods=["POST"])
def dialogflow_webhook():
    data = request.get_json(silent=True) or {}

    # Minimal safe response for Dialogflow
    return jsonify({
        "fulfillmentText": "Thanks — I’ve got that."
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
