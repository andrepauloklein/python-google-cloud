from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def verificar_idade():
    if request.method == "POST":
        idade = int(request.form["idade"])
        if idade >= 18:
            return "Maior de Idade"
        else:
            return "PROIBIDO"
    return '''
        <form method="post">
            Digite sua idade: <input type="number" name="idade">
            <input type="submit" value="Enviar">
        </form>
    '''

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)