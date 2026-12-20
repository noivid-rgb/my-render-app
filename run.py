import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Hello, Render! 🚀</h1>
    <p>太棒了！這是我成功部署的第一個雲端網頁！</p>
    <p>CI/CD 自動部署測試成功！</p>
    """


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "5000")),
        debug=False,
    )
