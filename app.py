import os
from flask import Flask

app = Flask(__name__)

# Read environment variable (default to "Flask in Docker" if not set)
APP_MESSAGE = os.getenv("APP_MESSAGE", "Hello from Flask in Docker!")

@app.route('/')
def home():
    return f"""
    <html>
        <head>
            <title>Flask App</title>
        </head>
        <body style="margin:0; padding:0; background-color:#f0f8ff;">
            <h1 style="color:orange; text-align:center; margin-top:30px;">
                {APP_MESSAGE}
            </h1>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9090)
