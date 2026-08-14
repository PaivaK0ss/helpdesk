from flask import Blueprint, request, jsonify
from services.chamado_service import ChamadoService

chamado_bp = Blueprint("chamados", __name__)

# GET /chamados
@chamado_bp.route("/chamados", methods=["GET"])
def listar_chamados():
    chamados = ChamadoService.listar()
    return jsonify([c.to_dict() for c in chamados])

# POST /chamados
@chamado_bp.route("/chamados", methods=["POST"])
def cadastrar_chamado():
    dados = request.json
    resposta, status = ChamadoService.cadastrar(dados)
    return jsonify(resposta), status

# PUT /chamados/<id>
@chamado_bp.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    dados = request.json
    resposta, status = ChamadoService.atualizar(id, dados)
    return jsonify(resposta), status

# DELETE /chamados/<id>
@chamado_bp.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    resposta, status = ChamadoService.excluir(id)
    return jsonify(resposta), status

# PATCH /chamados/<id>/iniciar
@chamado_bp.route("/chamados/<int:id>/iniciar", methods=["PATCH"])
def iniciar_chamado(id):
    resposta, status = ChamadoService.iniciar(id)
    return jsonify(resposta), status

# PATCH /chamados/<id>/encerrar
@chamado_bp.route("/chamados/<int:id>/encerrar", methods=["PATCH"])
def encerrar_chamado(id):
    resposta, status = ChamadoService.encerrar(id)
    return jsonify(resposta), status

# GET /chamados/abertos
@chamado_bp.route("/chamados/abertos", methods=["GET"])
def chamados_abertos():
    chamados = ChamadoService.listar_abertos()
    return jsonify([c.to_dict() for c in chamados])

# GET /chamados/prioridade/alta
@chamado_bp.route("/chamados/prioridade/alta", methods=["GET"])
def chamados_prioridade_alta():
    chamados = ChamadoService.listar_prioridade_alta()
    return jsonify([c.to_dict() for c in chamados])