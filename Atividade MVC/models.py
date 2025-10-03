class UsuarioModel:
    # Simula um 'banco de dados' em memória e a lógica de negócio.
    # Em um projeto real, aqui estariam as chamadas ao SQLAlchemy, etc.

    # Dados em memória para simplificar

    _usuarios = [
    {'id': 1, 'nome': 'Ana Silva', 'email': 'ana@gmail.com', 'senha': '1234', 'admin': False},
    {'id': 2, 'nome': 'Bruno Costa', 'email': 'bruno@gmail.com', 'senha': '12', 'admin': False}
    ]
    _next_id = 3

    def get_todos(self):
        # Retorna todos os usuários
        return self._usuarios
    
    def get_um(self, user_id):
        # Retorna um único usuário pelo ID.
        for user in self._usuarios:
            if user['id'] == user_id:
                return user
        return None
    
    def salvar(self, nome, email, senha, admin):
        # Salva um novo usuário e retorna ele.

        novo_usuario = {'id': self._next_id, 'nome': nome, 'email': email, 'senha': senha, 'admin': admin}
        self._usuarios.append(novo_usuario)
        self._next_id += 1
        return novo_usuario