from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime # 日付を扱うためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

    # <input type="checkbox" id="is_settai" name="is_settai" value="on">
    # チェックがあるときだけ "on" が届き、ないときは None になる
    is_settai = request.form.get("is_settai")

    # 接待モードの場合、CPUは必ず負ける手を出す
    if is_settai:
        # 後出し（未選択）でもグーを出したことにする
        if hand is None:
            hand = "rock"

        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    # じゃんけん処理
    is_win = False # プレイヤーが勝ったときだけ True にする
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           is_win=is_win,
                           name=name,
                           hand=hand,
                           cpu=cpu)


# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    # 占いの入力画面のテンプレートを呼び出し
    return render_template('uranai_form.html')


# 5. 占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    # <input type="text" id="name" name="name">
    name = request.form.get("name", "").strip()

    # <input type="date" id="birthday" name="birthday">
    birthday = request.form.get("birthday", "")

    # 生年月日を日付に変換する（未入力や不正な日付の場合は None にする）
    try:
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")
    except ValueError:
        birth_date = None

    # 占い処理
    if not name or birth_date is None:
        uranai_rank = 1
        result_message = "入力不備で占えませんでした"
    else:
        # 現在日付と生年月日をyyyyMMdd形式の数値にする
        today_int = int(datetime.now().strftime("%Y%m%d"))
        birth_int = int(birth_date.strftime("%Y%m%d"))

        results_table = [5, 1, 3, 2, 4]
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        uranai_rank = results_table[index]

        if uranai_rank == 5:
            result_message = "満月の日。思い切って動くほど、うまくいきます。"
        elif uranai_rank == 4:
            result_message = "もうすぐ満月。誰かに声をかけると良いことがありそうです。"
        elif uranai_rank == 3:
            result_message = "半月の日。いつものペースで過ごすのがいちばんです。"
        elif uranai_rank == 2:
            result_message = "三日月の日。出かける前に持ち物をもう一度確認しましょう。"
        else:
            result_message = "新月から間もない細い月。今日は早めに休んで力をためましょう。"

    return render_template('uranai_play.html',
                           name=name,
                           uranai_rank=uranai_rank,
                           result_message=result_message)


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)
