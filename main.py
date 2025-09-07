from pymongo import MongoClient
from flask import Flask, request, render_template,url_for,redirect
import smtplib

client = MongoClient(host="localhost", port=27017)
db = client["Japanese_learning"]
hiragana = db["hiragana"]
textbook = db["textbook"]
custom = db["custom"]

app = Flask(__name__)

qs_array = {}
ans_array = {}
user_answer = []

def refresh() :
    global qs_array, ans_array, user_answer

    qs_array = {
        "hiragana": [w["Japanese"] for w in hiragana.find()],
        "textbook": [w["Chinese"] for w in textbook.find()],
        "custom": [w["Chinese"] for w in custom.find()]
    }

    ans_array = {
        "hiragana": [w["roma"] for w in hiragana.find()],
        "textbook": [w["Japanese"] for w in textbook.find()],
        "custom": [w["Japanese"] for w in custom.find()]
    }

    user_answer = ["" for i in range(200)]

@app.route('/')
def index():
    refresh()
    return render_template('index.html')
    
# 顯示選定題庫
@app.route('/start_quiz', methods=['POST'])
def start_quiz():
    quiz_type = request.form.get('quiz_type')
    if quiz_type not in qs_array:
        return redirect(url_for('index'))

    # 將題庫類型及題目傳遞到 question.html
    return redirect(url_for('question', num=0, quiz_type=quiz_type))

# 顯示建立題庫頁面
@app.route('/show_build')
def show_build():
    return redirect(url_for('build'))

# 建立題庫頁面
@app.route('/build')
def build():
    questions = qs_array.get("custom", [])
    anss = ans_array.get("custom", [])

    return render_template('build.html', questions=questions, anss=anss)

# 新增一題
@app.route('/add_question', methods=['POST'])
def add_question():
    chinese = request.form.get('question')
    japanese = request.form.get('answer')

    custom_word = {"Japanese" : japanese, "Chinese" : chinese}
    custom.insert_one(custom_word)

    refresh()
    questions = qs_array.get("custom", [])
    anss = ans_array.get("custom", [])

    return redirect(url_for('build', questions=questions, anss=anss))

# 刪除一題
@app.route('/delete_question', methods=['POST'])
def delete_question():
    qs = request.form.get('question_id')
    ans = request.form.get('ans_id')
    custom.delete_one({"Japanese" : ans, "Chinese" : qs})
    
    refresh()
    questions = qs_array.get("custom", [])
    anss = ans_array.get("custom", [])

    return redirect(url_for('build', questions=questions, anss=anss))

# 題目頁
@app.route('/question/<int:num>/<quiz_type>')
def question(num, quiz_type):
    questions = qs_array.get(quiz_type, [])

    # 確保題號在範圍內
    if num < 0:
        num = 0
    elif num >= len(questions):
        num = len(questions) - 1

    # 取得當前題目
    current_question = questions[num]
    return render_template('question.html', question=current_question, num=num, total=len(questions), quiz_type=quiz_type)

# 交一題
@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    global user_answer
    answer = request.form.get('answer')
    question_id = int(request.form.get('question_id'))
    q_type = request.form.get('quiz_type')

    user_answer[question_id] = answer

    return redirect(url_for('question', num=question_id + 1, quiz_type=q_type))

# 分數顯示
@app.route('/cal_score/<quiz_type>', methods=['POST'])
def cal_score(quiz_type):
    global user_answer
    questions = qs_array.get(quiz_type, [])
    score = 0
    wrong = []

    for i in range(len(questions)) :
        if user_answer[i] == ans_array.get(quiz_type, [])[i] :
            score = score + 1
        else :
            wrong.append({"question":qs_array.get(quiz_type, [])[i], "user_answer":user_answer[i], "correct_answer":ans_array.get(quiz_type, [])[i]})

    final_score = round(100*score / len(questions))
    
    # 取得當前題目
    return render_template('score.html', score=score, total_questions=len(questions), accuracy=final_score, wrong_answers=wrong)

# feedback
@app.route('/feedback')
def feedback():
    return render_template('feedback.html')

@app.route('/submit_feedback', methods=['POST'])
def submit_feedback():
    content = request.form.get('feedback')

    smtp=smtplib.SMTP('smtp.gmail.com', 587)
    smtp.ehlo()
    smtp.starttls()
    smtp.login('','')
    from_addr=''
    to_addr=""
    msg="Subject:Japanese learning web feed back\n" + content
    status=smtp.sendmail(from_addr, to_addr, msg)#加密文件，避免私密信息被截取
    if status=={}:
        print("郵件傳送成功!")
    else:
        print("郵件傳送失敗!")
    smtp.quit()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
