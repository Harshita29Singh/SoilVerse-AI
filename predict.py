
from flask import Flask, request, jsonify, send_file
import joblib
import pandas as pd

app = Flask(__name__)

# Load your existing trained ML model
model = joblib.load("soil_model.pkl")


@app.route("/")
def home():
    return send_file("soil-lab.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        sand = float(data["sand"])
        silt = float(data["silt"])
        clay = float(data["clay"])

        if any(x < 0 or x > 100 for x in [sand, silt, clay]):
            return jsonify({"error": "Values must be between 0 and 100."}), 400

        if abs(sand + silt + clay - 100) > 1:
            return jsonify({
                "error": "Sand, silt and clay must add up to approximately 100%."
            }), 400

        sample = pd.DataFrame(
            [[sand, silt, clay]],
            columns=["sand_pct", "silt_pct", "clay_pct"]
        )

        prediction = model.predict(sample)[0]

        return jsonify({
            "prediction": str(prediction)
        })

    except (ValueError, KeyError, TypeError):
        return jsonify({"error": "Please enter valid numbers."}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
