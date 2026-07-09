from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QGroupBox, QRadioButton, QButtonGroup
from random import shuffle, randint

class question(): # class untuk menyimpan pertanyaan dan jawaban
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

question_list = [] #list kosong digunakan untuk menyampung soal 
question_list.append(question('negara mana yang kita tempatin ?', 'indonesia', 'portugis', 'jokowi', 'arab saudi')) # untuk menambahkan pertanyaan kedalam list
question_list.append(question('arti what apa ?', 'apa', 'ya apa?', 'dimana', 'siapa')) # 
question_list.append(question('siapa aku? ', 'manusia', 'monster', 'boboboy', 'upin dan ipin')) #   

# kode untuk tampilannya 
app = QApplication([])

btn_OK = QPushButton('Answer')
lb_Question = QLabel('The most difficult question in ther world!')

lb_Question.setFont(QFont('Arial', 30))

RadioGroupBox = QGroupBox("Answer options")

rbtn_1 = QRadioButton('Option 1')
rbtn_2 = QRadioButton('Option 2')
rbtn_3 = QRadioButton('Option 3')
rbtn_4 = QRadioButton('Option 4')

rbtn_1.setFont(QFont('Arial', 100))

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)

AnsGroupBox = QGroupBox('Test result')
lb_Result = QLabel('Are you correct or not?')
lb_Correct = QLabel('the answer will be here!')

layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, alignment = (Qt.AlignLeft | Qt.AlignTop))
layout_res.addWidget(lb_Correct, alignment = Qt.AlignHCenter, stretch = 2)
AnsGroupBox.setLayout(layout_res)

layout_line1 = QHBoxLayout() 
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(lb_Question, alignment = (Qt.AlignHCenter | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()

layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch = 2)
layout_line3.addStretch(1)

layout_card = QVBoxLayout()

layout_card.addLayout(layout_line1, stretch = 2)
layout_card.addLayout(layout_line2, stretch = 8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch = 1)
layout_card.addStretch(1)
layout_card.setSpacing(5)
# batas tampilan 

def show_result(): # untuk menampilan "halaman correct dan incorrect" 
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Next question')

def show_question(): # untuk menampilkan halaman soal
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText("Answer")
    
    # agar tombol jawaban tidak terdapat titik hitamnya setelah berganti soal
    RadioGroup.setExclusive(False) 
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)
    # ---------------------------

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4] # list tombol

def ask(q: question):
    shuffle(answers) # mengacak posisi tombol
    answers[0].setText(q.right_answer) # jawaban benar agar di index ke nol(0) 
    
    # untuk jawaban salah index 1, 2, 3
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_Question.setText(q.question)
    lb_Correct.setText(q.right_answer)
    show_question()
    #--------------------------------

def show_correct(res): # untuk menampilkan jawaban benar
    lb_Result.setText(res)
    show_result()

def check_answer(): # untuk ngecek "apakah jawaban yang dipilih benar atau salah"
    if answers[0].isChecked():
        # jawaban bener
        show_correct('Correct!')
        window.score += 1
        print('Statistics\n-Total question: ', window.total, '\n-Right answer: ', window.score)
        print('Rating: ',(window.score/window.total*100), '%')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct("Incorect!")
            # jawaban salah
            print('Rating: ', (window.score/window.total*100), '%')

def next_question():  
    window.total += 1
    print('Statistics\n-Total question:', window.total, '\n-Right answer:', window.score)
    cur_question = randint(0, len(question_list)- 1)
    q = question_list[cur_question]
    ask(q) 

def click_OK(): # fungsi yang jalan setiap tombol yang di klik 
    if btn_OK.text() == 'Answer':
        check_answer() # ketika tombol yang di klik memilki teks asnwer maka yang jalan "check_asnwer"
    else:
        next_question() # ketika tombol yang di klik memilki teks question maka yang jalan "next_question"

window = QWidget() # untuk membuat window utama
window.setLayout(layout_card) # isi window tersebut dengan tampilan yang dibuat di "layout_card"
window.setWindowTitle('Memory Card') # judul windownya
btn_OK.clicked.connect(click_OK)
window.score = 0
window.total = 0
next_question()
window.resize(832, 700) # mengatur ukuran windownya
window.show() # menampilkan window kelayar

app.exec() # mejalankan window ke layar

