from random import (shuffle, randint)
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
        QApplication, QWidget, 
        QHBoxLayout, QVBoxLayout, 
        QGroupBox, QRadioButton,  
        QPushButton, QLabel, QButtonGroup)

class Question():
    def __init__ (self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

questions_list = []
questions_list.append(Question("Национальный язык Бразилии", "Португальский", "Бразильский", "Испанский", "Итальянский"))
questions_list.append(Question('Какого цвета нет на флаге России?', 'Зелёный', 'Красный', 'Белый', 'Синий'))
questions_list.append(Question('Национальная хижина якутов', 'Ураса', 'Юрта', 'Иглу', 'Хата'))

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Memory card')

#вопросы
lb_Question = QLabel("Какой национальности не существует?")
btn_OK = QPushButton("Ответить")

mini_wind = QGroupBox("Варианты ответа")

qwes1 = QRadioButton('Энцы')
qwes2 = QRadioButton('Смурфы') 
qwes3 = QRadioButton('Чулымцы')
qwes4 = QRadioButton('Алеуты')

#ответы
AnsGroupBox = QGroupBox('Результат теста')
lb_Result = QLabel('прав ты или нет?')
lb_Correct = QLabel('Ответ будет тут!')

layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, alignment = Qt.AlignCenter)
layout_res.addWidget(lb_Correct, alignment = Qt.AlignCenter)
AnsGroupBox.setLayout(layout_res)

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(qwes1)
layout_ans2.addWidget(qwes2)
layout_ans3.addWidget(qwes3)
layout_ans3.addWidget(qwes4)

RadioGroup = QButtonGroup()
RadioGroup.addButton(qwes1)
RadioGroup.addButton(qwes2)
RadioGroup.addButton(qwes3)
RadioGroup.addButton(qwes4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

mini_wind.setLayout(layout_ans1)

layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(lb_Question, alignment = Qt.AlignCenter)
layout_line2.addWidget(mini_wind)
layout_line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()
layout_line3.addWidget(btn_OK)

answers = [qwes1, qwes2, qwes3, qwes4]

def show_result():
    mini_wind.hide()
    AnsGroupBox.show()
    btn_OK.setText('следующий вопрос')

def show_question():
    mini_wind.show()
    AnsGroupBox.hide()
    btn_OK.setText('Ответить')
    RadioGroup.setExclusive(False)
    qwes1.setChecked(False)
    qwes2.setChecked(False)
    qwes3.setChecked(False)
    qwes4.setChecked(False)
    RadioGroup.setExclusive(True)

def start_test():
    if 'Ответить' == btn_OK.text():
        show_result()
    else:
        show_question()

def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_Question.setText(q.question)
    lb_Correct.setText(q.right_answer)
    show_question()

def show_correct(res):
    lb_Result.setText(res)
    show_result()

main_win.score = 0
main_win.total = 0

def check_answer():
    if answers[0].isChecked():
        show_correct('Правильно')
        min_win.score += 1
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct('Неверно!')

def next_question():
    cur_question = randint(0, len(questions_list) - 1)
    main_win.total += 1
    print('Ваши ответы верны на',main_win.score/main_win.total*100,'%')
    q = questions_list [cur_question]
    ask(q)

def click_OK():
    if btn_OK.text() == 'Ответить':
        check_answer()
    else:
        next_question()

layout_card = QVBoxLayout()

layout_card.addLayout(layout_line1)
layout_card.addLayout(layout_line2)
layout_card.addLayout(layout_line3)
main_win.setLayout(layout_card)
btn_OK.clicked.connect(click_OK)

main_win.show()
app.exec_()
