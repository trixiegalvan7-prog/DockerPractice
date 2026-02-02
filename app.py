from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return f"Hello from Docker! I'm running on {os.uname().nodename if hasattr(os, 'uname') else 'Windows Container'}\n"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
