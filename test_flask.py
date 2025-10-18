"""Simple test Flask app to verify basic functionality"""
from flask import Flask

app = Flask(__name__)

@app.route('/')
def test():
    return "Test Flask app is working!"

@app.route('/test-endpoint', methods=['POST'])
def test_post():
    print("POST request received!")
    return {"status": "ok"}

if __name__ == '__main__':
    print("Starting test Flask app...")
    app.run(host='0.0.0.0', port=5001, debug=True)