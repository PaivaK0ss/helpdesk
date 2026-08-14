from models.chamado import Chamado
from repositories.chamado_repository import ChamadoRepository
from repositories.usuario_repository import UsuarioRepository

class ChamadoService:
    PRIORIDADES = ["Baixa", "Média", "Alta"]

    @staticmethod
    def listar():
        return ChamadoRepository.listar()

    @staticmethod
    def buscar_por_id(id):
        return ChamadoRepository.buscar_por_id(id)

    @staticmethod
    def cadastrar(dados):
        titulo = dados.get("titulo")
        descricao = dados.get("descricao")
        prioridade = dados.get("prioridade")
        tecnico = dados.get("tecnico")
        usuario_id = dados.get("usuario_id")
        if not titulo:
            return {"erro": "Título é obrigatório."}, 400
        if len(titulo) < 5:
            return {"erro": "Título deve possuir pelo menos 5 caracteres."}, 400
        if not descricao:
            return {"erro": "Descrição é obrigatória."}, 400
        if len(descricao) < 10:
            return {"erro": "Descrição deve possuir pelo menos 10 caracteres."}, 400
        if prioridade not in ChamadoService.PRIORIDADES:
            return {
                "erro": "Prioridade deve ser Baixa, Média ou Alta."
            }, 400
        usuario = UsuarioRepository.buscar_por_id(usuario_id)
        if not usuario:
            return {"erro": "Usuário não encontrado."}, 404
        if prioridade == "Alta":
            quantidade = ChamadoRepository.contar_altos_abertos(usuario_id)
            if quantidade >= 5:
                return {
                    "erro": "O usuário já possui 5 chamados de prioridade alta em aberto."
                }, 400
        chamado = Chamado(
            titulo=titulo,
            descricao=descricao,
            prioridade=prioridade,
            status="Aberto",
            tecnico=tecnico,
            usuario_id=usuario_id
        )
        ChamadoRepository.adicionar(chamado)
        return chamado.to_dict(), 201

    @staticmethod
    def atualizar(id, dados):
        chamado = ChamadoRepository.buscar_por_id(id)
        if not chamado:
            return {"erro": "Chamado não encontrado."}, 404
        titulo = dados.get("titulo")
        descricao = dados.get("descricao")
        prioridade = dados.get("prioridade")
        tecnico = dados.get("tecnico")
        usuario_id = dados.get("usuario_id")
        if not titulo:
            return {"erro": "Título é obrigatório."}, 400
        if len(titulo) < 5:
            return {"erro": "Título deve possuir pelo menos 5 caracteres."}, 400
        if not descricao:
            return {"erro": "Descrição é obrigatória."}, 400
        if len(descricao) < 10:
            return {"erro": "Descrição deve possuir pelo menos 10 caracteres."}, 400
        if prioridade not in ChamadoService.PRIORIDADES:
            return {"erro": "Prioridade inválida."}, 400
        usuario = UsuarioRepository.buscar_por_id(usuario_id)
        if not usuario:
            return {"erro": "Usuário não encontrado."}, 404
        chamado.titulo = titulo
        chamado.descricao = descricao
        chamado.prioridade = prioridade
        chamado.tecnico = tecnico
        chamado.usuario_id = usuario_id
        ChamadoRepository.atualizar()
        return chamado.to_dict(), 200

    @staticmethod
    def excluir(id):
        chamado = ChamadoRepository.buscar_por_id(id)
        if not chamado:
            return {"erro": "Chamado não encontrado."}, 404
        ChamadoRepository.excluir(chamado)
        return {"mensagem": "Chamado removido com sucesso."}, 200

    @staticmethod
    def iniciar(id):
        chamado = ChamadoRepository.buscar_por_id(id)
        if not chamado:
            return {"erro": "Chamado não encontrado."}, 404
        if chamado.status != "Aberto":
            return {
                "erro": "Somente chamados abertos podem iniciar atendimento."
            }, 400
        chamado.status = "Em atendimento"
        ChamadoRepository.atualizar()
        return chamado.to_dict(), 200

    @staticmethod
    def encerrar(id):
        chamado = ChamadoRepository.buscar_por_id(id)
        if not chamado:
            return {"erro": "Chamado não encontrado."}, 404
        if chamado.status != "Em atendimento":
            return {
                "erro": "Somente chamados em atendimento podem ser encerrados."
            }, 400
        chamado.status = "Encerrado"
        ChamadoRepository.atualizar()
        return chamado.to_dict(), 200

    @staticmethod
    def listar_abertos():
        return ChamadoRepository.listar_abertos()

    @staticmethod
    def listar_prioridade_alta():
        return ChamadoRepository.listar_prioridade_alta()

    @staticmethod
    def estatisticas():
        return {
            "usuarios": UsuarioRepository.listar().__len__(),
            "chamados": ChamadoRepository.contar(),
            "abertos": ChamadoRepository.contar_por_status("Aberto"),
            "em_atendimento": ChamadoRepository.contar_por_status("Em atendimento"),
            "encerrados": ChamadoRepository.contar_por_status("Encerrado")
        }