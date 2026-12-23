from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
  return """
    <h1>Hello, Docker! 🚀</h1>
    <p>太棒了！這是我成功部署的第一個Gunicorn雲端Flask網頁！</p>
    """