from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

pessoa ={
    'nome': 'Manuela',
    'idade': 16,
    'email': "manuela@gmail.com",
    'rg': 12345678
}
@app.route('/teste')
def index():
    return render_template('home.html', pessoa=pessoa)

alunos=[]

@app.route("/",methods=("POST","GET"))
def home():
   nome=request.form.get("nome")
   idade=request.form.get("idade")
   email=request.form.get("email")
   rg=request.form.get("rg")
   alunos.append({"nome":nome, "idade":idade,"email":email,"rg":rg})
   return render_template("register.html", alunos=alunos)












app.run(debug=True)