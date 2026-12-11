from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "return "Hello from my shop! Jenkins CI/CD automatic trigger test."

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)