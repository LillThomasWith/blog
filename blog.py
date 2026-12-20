from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def main_page():
    file = open("index.html", encoding="utf-8")
    code = file.read()
    file.close()
    return code

@app.route('/blog/1')
def post_1():
    file = open("post_1.html", encoding="utf-8")
    code = file.read()
    file.close()
    return render_template('post_1.html')

@app.route('/blog/2')
def post_2():
    file = open("post_2.html", encoding="utf-8")
    code = file.read()
    file.close()
    return code

@app.route('/secret/1')
def post_3():
    file = open("post_3.html", encoding="utf-8")
    code = file.read()
    file.close()
    return code


@app.route('/about')
def about():
    return "<h1>Обо мне</h1><p>Меня зовут Ирина, я увлекаюсь программированием и рисованием</p>"

app.run(debug=True)

file = open("index.html")
code = file.read()

