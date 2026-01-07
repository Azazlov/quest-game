from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('start.html')

# Стартовая страница
@app.route('/start')
def start():
    return render_template('start.html')

# Уровень 1
@app.route('/forest')
def forest():
    return render_template('forest.html')

# Уровень 2
@app.route('/cave')
def cave():
    return render_template('cave.html')

# Уровень 3
@app.route('/bridge')
def bridge():
    return render_template('bridge.html')

# Финал — поздравление
@app.route('/congrats')
def congrats():
    return render_template('congrats.html')

# Обработка неправильных путей
@app.route('/<path:invalid>')
def not_found(invalid):
    return render_template('404.html', path=invalid), 404
# Запуск
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)