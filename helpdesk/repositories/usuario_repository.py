from models.usuario import Usuario
from database import db

class UsuarioRepository:
    @staticmethod
    def listar():
        return Usuario.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Usuario.query.get(id)

    @staticmethod
    def buscar_por_email(email):
        return Usuario.query.filter_by(email=email).first()

    @staticmethod
    def adicionar(usuario):
        db.session.add(usuario)
        db.session.commit()
        return usuario

    @staticmethod
    def atualizar():
        db.session.commit()

    @staticmethod
    def excluir(usuario):
        db.session.delete(usuario)
        db.session.commit()