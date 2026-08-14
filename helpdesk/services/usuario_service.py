from models.usuario import Usuario
from repositories.usuario_repository import UsuarioRepository

class UsuarioService:
    @staticmethod
    def listar():
        return UsuarioRepository.listar()

    @staticmethod
    def buscar_por_id(id):
        return UsuarioRepository.buscar_por_id(id)

    @staticmethod
    def cadastrar(dados):
        nome = dados.get("nome")
        email = dados.get("email")
        setor = dados.get("setor")
        if not nome:
            return {"erro": "Nome é obrigatório."}, 400
        if not email:
            return {"erro": "E-mail é obrigatório."}, 400
        if UsuarioRepository.buscar_por_email(email):
            return {"erro": "Já existe um usuário com esse e-mail."}, 409
        usuario = Usuario(
            nome=nome,
            email=email,
            setor=setor
        )
        UsuarioRepository.adicionar(usuario)
        return usuario.to_dict(), 201

    @staticmethod
    def atualizar(id, dados):
        usuario = UsuarioRepository.buscar_por_id(id)
        if not usuario:
            return {"erro": "Usuário não encontrado."}, 404
        nome = dados.get("nome")
        email = dados.get("email")
        setor = dados.get("setor")
        if not nome:
            return {"erro": "Nome é obrigatório."}, 400
        if not email:
            return {"erro": "E-mail é obrigatório."}, 400
        outro = UsuarioRepository.buscar_por_email(email)
        if outro and outro.id != usuario.id:
            return {"erro": "Já existe outro usuário com esse e-mail."}, 409
        usuario.nome = nome
        usuario.email = email
        usuario.setor = setor
        UsuarioRepository.atualizar()
        return usuario.to_dict(), 200

    @staticmethod
    def excluir(id):
        usuario = UsuarioRepository.buscar_por_id(id)
        if not usuario:
            return {"erro": "Usuário não encontrado."}, 404
        if len(usuario.chamados) > 0:
            return {
                "erro": "Não é permitido excluir um usuário que possui chamados."
            }, 400
        UsuarioRepository.excluir(usuario)
        return {"mensagem": "Usuário removido com sucesso."}, 200