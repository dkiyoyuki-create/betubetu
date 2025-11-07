from flask import Flask, jsonify
from quiz_data import load_quiz_data

app = Flask(__name__)

@app.route("/api/quiz")
def get_quiz():
    """
    🎯 クイズデータをJSON形式で返すAPI
    ブラウザからアクセスすると、イントロドンクイズ用のデータが返る。
    """
    quiz = load_quiz_data()
    return jsonify(quiz)

if __name__ == "__main__":
    app.run(debug=True)
