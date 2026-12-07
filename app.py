from flask import Flask, render_template, request
from calculadora import calcular

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def inicio():

    resultado = None

    if request.method == "POST":
        equacao = request.form.get("equacao")
        resultado = calcular(equacao)

    return render_template("index.html", resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)