from flask import Flask, request, jsonify
import pandas as pd

app = Flask(__name__)

# Đọc Excel 1 lần
df = pd.read_excel("DS.xlsx")
data_list = df.iloc[1:, 3].astype(str).values

@app.route("/")
def home():
    return open("index.html", encoding="utf-8").read()

@app.route("/check", methods=["POST"])
def check_qr():
    qr_data = request.json["data"]

    if qr_data in data_list:
        return jsonify(ok=True, message="Accepted")
    else:
        return jsonify(ok=False, message="Not accepted")

if __name__ == "_main_":
    app.run(debug=True)