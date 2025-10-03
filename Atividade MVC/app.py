from flask import Flask, render_template, request, redirect, url_for, session
from models import UsuarioModel # Importa nosso Modelo

app = Flask(__name__)
usuario_model = UsuarioModel() # Instancia o Modelo

app.config['SECRET_KEY'] = 'bunda'

def init():
    session['logado'] = False
    return session['logado']

@app.route('/')
def homepage():
    if not session.get('logado'):
        init()
    if session['logado'] == False:
        return redirect(url_for('login'))
    else:
        return render_template('homepage.html')
    
@app.route('/login', methods=['POST','GET'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    else:
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']

        for usuario in usuario_model._usuarios:
            print(usuario)
            if nome == usuario['nome'] and email == usuario['email'] and senha == usuario['senha']:
                session['logado'] = True
                session['usuario'] = usuario
                return redirect(url_for('homepage'))

@app.route('/usuarios')
def listar_usuarios():
    # 1. Controle pede os dados ao Modelo.
    # 2. Modelo retorna a lista de usuários.
    # 3. Controle entrega a lista para a Visão renderizar.
    usuarios = usuario_model.get_todos()
    return render_template('usuarios.html', session['usuario'], lista_de_usuarios = usuarios, )

@app.route('/usuarios/novo', methods=['POST'])
def adicionar_usuario():
    # 1. Controle recebe os dados do formulário (enviados pela Visão);
    # 2. Controle pede para o Modelo salvar os novos dados.
    # 3. Controle redireciona o usuário para a página principal.

    nome = request.form['nome']
    email = request.form['email']
    usuario_model.salvar(nome, email)
    return redirect(url_for('listar_usuarios'))

    # para fazer o controle de usuário na lógica esta com um erro de controle de acesso, (usar roles para separar os papeis, todo mundo é usuario mas existe tipos)
    # se usuario logado papel = admin, adicionar novo usuario, senão trazer mensagem de erro
if __name__ == '__main__':
    app.run(debug=True)