from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def main_page():
    return render_template("index.html", title = "Главная")

@app.route('/blog/1')
def post1_page():
    return render_template("post_1.html", title = "Мои любимые игры")

@app.route('/blog/2')
def post2_page():
    return render_template("post_2.html", title = "Обо мне")

@app.route('/blog/3')
def post3_page():
    return render_template("post_3.html", title = ".")

if __name__ == "__main__":
    app.run(debug=True)