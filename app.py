from flask import Flask, render_template, send_file
import os
import random
from quiz_data import quiz_data

app = Flask(__name__)

# 🎵 音源フォルダ（OneDrive の iTunes 音源）
MUSIC_FOLDER = r"C:\Users\OWNER\OneDrive\Music\iTunes\iTunes Media\Music"

@app.route("/")
def index():
    """
    🎮 ゲームメイン画面を表示
    - quiz_data から全曲を取得してランダム順に出題
    - 例: quiz_data に30問あれば30問すべて出題
    """
    quiz = quiz_data.copy()   # 元の配列を保護（破壊しないようコピー）
    random.shuffle(quiz)      # 出題順をランダムに
    return render_template("index.html", quiz=quiz)

@app.route("/play_audio/<filename>")
def play_audio(filename):
    """
    🎵 指定された .m4a ファイルを MUSIC_FOLDER 以下から検索して返す
    """
    for root, dirs, files in os.walk(MUSIC_FOLDER):
        if filename in files:
            file_path = os.path.join(root, filename)
            # ファイルが見つかったら返す
            return send_file(file_path, mimetype="audio/m4a")

    # ファイルが見つからなかった場合
    return "ファイルが見つかりません", 404

if __name__ == "__main__":
    # Flaskアプリをデバッグモードで起動（ポート8070）
    app.run(debug=True, port=8070)
