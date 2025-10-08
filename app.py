from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ""
    expression = ""

    if request.method == 'POST':
        expression = request.form.get('expression', '')
        expression = expression.replace('×', '*').replace('÷', '/')

        try:
            result = eval(expression)
        except Exception:
            result = "Error"
    return render_template('index.html', expression=expression, result=result)


if __name__ == '__main__':
    app.run(debug=True)
