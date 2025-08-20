from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    mensagem = ""
    if request.method == "POST":
        try:
            idade = int(request.form["idade"])
            if idade > 60:
                mensagem = "Muito maior de idade"
            elif idade > 18:
                mensagem = "Maior de idade"
            elif idade > 5:
                mensagem = "Menor de idade"
            else:
                mensagem = "Nene"
        except (ValueError, KeyError):
            mensagem = "Por favor, insira uma idade válida."
    return render_template("index.html", mensagem=mensagem)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)