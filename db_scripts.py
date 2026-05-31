import sqlite3
db_name = 'quiz.sqlite'
conn = None
curor = None
 
 
def open():
    global conn, cursor
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
 
 
def close():
    cursor.close()
    conn.close()
 
 
def do(query):
    cursor.execute(query)
    conn.commit()
 
 
def clear_db():
    ''' удаляет все таблицы '''
    open()
    query = '''DROP TABLE IF EXISTS questions'''
    do(query)
    close()
 
def create():
    open()
    cursor.execute('''PRAGMA foreign_keys=on''')
    do('''CREATE TABLE IF NOT EXISTS questions(id INTEGER PRIMARY KEY, question VARCHAR, answer1 VARCHAR, answer2 VARCHAR, answer3 VARCHAR)''')
    close()
 
 
def add_quiz():
    questions = [
    ('Какой школьный предмет тебе нравится больше всего?','Математика','Русский язык/Литература','Биология/Химия'),
    ('Что ты больше любишь делать в свободное время?','Играть в игры или программировать','Читать книги или писать рассказы','Помогать друзьям или ухаживать за животными'),
    ('Как ты решаешь проблемы?','Ищу логическое решение','Советуюсь с другими','Пробую разные варианты'),
    ('Какую работу ты бы выбрал в будущем?','Создавать сайты или приложения','Лечить людей','Учить детей'),
    ('Какая похвала тебе приятнее?','Какой ты умный, сам разобрался!','Ты так заботишься о других!','Как интересно ты объясняешь!')
    ]
    open()
    cursor.executemany('''INSERT INTO questions (question, answer1, answer2, answer3) VALUES (?,?,?,?)''', questions)
    conn.commit()
    close()
 
 
def show(id):
    query = f'SELECT * FROM questions WHERE id = {id}' 
    open()
    cursor.execute(query)
    return cursor.fetchall()
    close()
 
 
def show_tables():
    show('questions')

clear_db()
create()
add_quiz()

