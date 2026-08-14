from database import db

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    setor = db.Column(db.String(100), nullable=True)

    chamados = db.relationship(
        "Chamado",
        back_populates="usuario",
        cascade="save-update, merge"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "setor": self.setor
        }