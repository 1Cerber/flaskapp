from flask import Flask, request, redirect, url_for
from flask import render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        password = request.form.get('password')

        if name == 'admin' and password == '1234':
            return redirect(url_for('main'))
        else:
            return "<h1>Неверный логин или пароль</h1>"

    return render_template('index.html')
    
@app.route('/main')
def main():
    return render_template('main.html')

if __name__ == '__main__':
    app.run()