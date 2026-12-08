from flask import Flask, request, render_template

app = Flask(__name__)


@app.route('/', methods=['POST', 'GET'])
def index():
    name = None
    if request.method == 'POST':
        name = request.form['nm']
    return render_template('index.html', name=name)


if __name__ == '__main__':
    app.run(debug=True)