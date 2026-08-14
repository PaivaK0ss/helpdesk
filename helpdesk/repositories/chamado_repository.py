from models.chamado import Chamado
from database import db

class ChamadoRepository:
    @staticmethod
    def listar():
        return Chamado.query.all()

    @staticmethod
    def buscar_por_id(id):
        return Chamado.query.get(id)

    @staticmethod
    def adicionar(chamado):
        db.session.add(chamado)
        db.session.commit()
        return chamado

    @staticmethod
    def atualizar():
        db.session.commit()

    @staticmethod
    def excluir(chamado):
        db.session.delete(chamado)
        db.session.commit()

    @staticmethod
    def listar_abertos():
        return Chamado.query.filter_by(status="Aberto").all()

    @staticmethod
    def listar_prioridade_alta():
        return Chamado.query.filter_by(prioridade="Alta").all()

    @staticmethod
    def contar():
        return Chamado.query.count()

    @staticmethod
    def contar_por_status(status):
        return Chamado.query.filter_by(status=status).count()

    @staticmethod
    def contar_altos_abertos(usuario_id):
        return Chamado.query.filter(
            Chamado.usuario_id == usuario_id,
            Chamado.prioridade == "Alta",
            Chamado.status != "Encerrado"
        ).count()