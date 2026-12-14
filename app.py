import os
from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.route("/")
def index():
    student = {
        "name": "Bùi Trung Tính",
        "mssv": "PH52302017",
        "shift": "T2.Ca.3",
        "framework": "Python Flask",
        "deploy_target": "Render (CI/CD via GitHub Actions)",
    }
    return render_template("index.html", student=student)


@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "cau1-python-flask"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
