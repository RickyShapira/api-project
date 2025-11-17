from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/your-endpoint")
def get_count():
    return jsonify({"count": 42})

@app.get("/GetServices")
def get_services():
    return jsonify({
        "services": [
            {"id": 1, "title": "שירות דירה לדוגמא"},
            {"id": 2, "title": "שירות אחר"},
            {"id": 3, "title": "שירות דיור ומשפחה"},
        ]
    })

if __name__ == "__main__":
    app.run(port=5000)
