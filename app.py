
from flask import Flask, jsonify, request
from flask_cors import CORS
import numpy as np

app = Flask(__name__)
CORS(app)

# Simple rule-based + pseudo-ML scoring
def decision_engine(income, region):
    score = income / 100000
    if region == "rural":
        score += 0.2
    return score

def fairness_check(region):
    return "Balanced" if region == "rural" else "Needs Review"

@app.route("/")
def home():
    return "AEADE Full System Running"

@app.route("/decision", methods=["POST"])
def decision():
    data = request.json
    income = int(data.get("income", 0))
    region = data.get("region", "urban")

    score = decision_engine(income, region)
    decision = "Approved" if score > 0.5 else "Rejected"
    fairness = fairness_check(region)

    explanation = f"Score computed as {round(score,2)} based on income and region."

    return jsonify({
        "decision": decision,
        "score": round(score,2),
        "fairness": fairness,
        "explanation": explanation
    })

if __name__ == "__main__":
    app.run(debug=True)
