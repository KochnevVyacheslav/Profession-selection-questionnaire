from flask import *
import os
import sqlite3
import db_scripts as db

doctor = "Врач — это благородная профессия, требующая высокого интеллектуального уровня, призвания и самоотдачи, направленная на сохранение жизни и здоровья людей. Доктор диагностирует, лечит и предотвращает заболевания, неся ответственность за пациента. Главными качествами являются профессионализм, человечность и готовность помочь."
programmist = "Программист — это специалист, который создает, тестирует и поддерживает программное обеспечение, используя языки программирования (Python, Java, C++, JS). Они превращают идеи в работающие приложения, игры, сайты и алгоритмы, управляющие цифровым миром. Это востребованная профессия с высокой зарплатой и перспективами, требующая аналитического склада ума и навыков решения задач."
teacher = "Учитель — это наставник, который не просто передает знания по предметам, но и формирует личность, прививая вечные ценности. Это профессия требует терпения, любви к детям, творчества и ответственности за воспитание будущих поколений. Учитель зажигает интерес к знаниям и помогает ученикам найти свое место в жизни."
programmist_points = 0
doctor_points = 0
teacher_points = 0
my_list = []
actions = ['question2','question3','question4','question5','result']
user_name = ''
def index():
    return render_template('index.html')

def question1():
    global user_name
    questions = db.show(1)
    if request.method == 'POST':
        user_name = request.form.get('username')
        for id,question,answer1,answer2,answer3 in questions:
            return render_template('question1.html',question = question,answer1 = answer1, answer2 = answer2, answer3 = answer3, actions = ['question2','question3','question4','question5','result'], i = 0)
    
def question2():
    global programmist_points
    global teacher_points
    global doctor_points
    if request.method == 'POST':
        selected_choice = request.form.get('choice')
        if selected_choice == "Математика":
            programmist_points += 1
        elif selected_choice == "Русский язык/Литература":
            teacher_points += 1
        else:
            doctor_points += 1
        my_list.append(selected_choice)

    questions = db.show(2)
    for id,question,answer1,answer2,answer3 in questions:
        return render_template('question1.html',question = question,answer1 = answer1, answer2 = answer2, answer3 = answer3, actions = ['question2','question3','question4','question5','result'], i = 1)

def question3():
    global programmist_points
    global teacher_points
    global doctor_points
    if request.method == 'POST':
        selected_choice = request.form.get('choice')
        if selected_choice == "Играть в игры или программировать":
            programmist_points += 1
        elif selected_choice == "Читать книги или писать рассказы":
            teacher_points += 1
        else:
            doctor_points += 1
        my_list.append(selected_choice)
    questions = db.show(3)
    for id,question,answer1,answer2,answer3 in questions:
       return render_template('question1.html',question = question,answer1 = answer1, answer2 = answer2, answer3 = answer3, actions = ['question2','question3','question4','question5','result'], i = 2)

def question4():
    global programmist_points
    global teacher_points
    global doctor_points
    if request.method == 'POST':
        selected_choice = request.form.get('choice')
        if selected_choice == "Ищу логическое решение":
            programmist_points += 1
        elif selected_choice == "Советуюсь с другими":
            doctor_points += 1
        else:
            teacher_points += 1
        my_list.append(selected_choice)
    questions = db.show(4)
    for id,question,answer1,answer2,answer3 in questions:
        return render_template('question1.html',question = question,answer1 = answer1, answer2 = answer2, answer3 = answer3, actions = ['question2','question3','question4','question5','result'], i = 3)

def question5():
    global programmist_points
    global teacher_points
    global doctor_points
    if request.method == 'POST':
        selected_choice = request.form.get('choice')
        if selected_choice == "Создавать сайты или приложения":
            programmist_points += 1
        elif selected_choice == "Лечить людей":
            doctor_points += 1
        else:
            teacher_points += 1
        my_list.append(selected_choice)
    questions = db.show(5)
    for id,question,answer1,answer2,answer3 in questions:
        return render_template('question1.html',question = question,answer1 = answer1, answer2 = answer2, answer3 = answer3, actions = ['question2','question3','question4','question5','result'], i = 4)

def result():
    global user_name
    global programmist_points
    global teacher_points
    global doctor_points
    if request.method == 'POST':
        selected_choice = request.form.get('choice')
        if selected_choice == "Какой ты умный, сам разобрался!":
            programmist_points += 1
        elif selected_choice == "Ты так заботишься о других!":
            doctor_points += 1
        else:
            teacher_points += 1
        my_list.append(selected_choice)
        if programmist_points > doctor_points:
            if programmist_points > teacher_points:
                return render_template('result.html', name=user_name, text = f'Твоя будущая профессия — программист. {programmist}', image = "https://avatars.mds.yandex.net/i?id=b935f6fb4181509baad9f1866030644371eb19fe-12471321-images-thumbs&n=13")
            else:
                return render_template('result.html', name=user_name, text = f'Твоя будущая профессия — учитель. {teacher}', image = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSH-Jqv6sICnp_g-hy3dzsHPk2EkdIPA7LNHA&s")
        elif doctor_points > teacher_points:
            return render_template('result.html', name=user_name, text = f'Твоя будущая профессия — врач. {doctor}', image = "https://media.istockphoto.com/id/1028847418/ru/%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%B0%D1%8F/%D0%B2%D0%B8%D0%B7%D0%B8%D1%82-%D0%B2%D1%80%D0%B0%D1%87%D0%B0-%D1%81-%D0%BF%D0%B0%D1%86%D0%B8%D0%B5%D0%BD%D1%82%D0%BE%D0%BC-%D0%B4%D0%BB%D1%8F-%D0%BA%D0%BE%D0%BD%D1%86%D0%B5%D0%BF%D1%86%D0%B8%D0%B8-%D0%BC%D0%B5%D0%B4%D0%B8%D1%86%D0%B8%D0%BD%D1%8B.jpg?s=612x612&w=0&k=20&c=R1_HG1dANUVKi6TNKZ8xCyjQLugYlsF89Bd2r-obtm0=")
        else:
            return render_template('result.html', name=user_name, text = f'Твоя будущая профессия — учитель. {teacher}', image = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSH-Jqv6sICnp_g-hy3dzsHPk2EkdIPA7LNHA&s")


conn = sqlite3.connect("questions.db")
cursor = conn.cursor()
conn.commit()

folder = os.getcwd() # запомнили текущую рабочую папку
# Создаём объект веб-приложения:
app = Flask(__name__, template_folder=folder, static_folder=folder) # первый параметр - имя модуля
                            # параметр с именем static_folder определяет имя папки, содержащей статичные файлы
                            # параметр с именем template_folder определяет имя папки, содержащей шаблоны
# создаём правило для URL '/': 
app.secret_key = 'your_secret_key_here_change_it'
app.add_url_rule('/', 'index', index)
app.add_url_rule('/question1', 'question1', question1, methods=['POST'])
app.add_url_rule('/question2', 'question2', question2, methods=['POST'])
app.add_url_rule('/question3', 'question3', question3, methods=['POST'])
app.add_url_rule('/question4', 'question4', question4, methods=['POST'])
app.add_url_rule('/question5', 'question5', question5, methods=['POST'])
app.add_url_rule('/result', 'result', result, methods=['POST'])

# Запускаем веб-сервер:
app.run()



