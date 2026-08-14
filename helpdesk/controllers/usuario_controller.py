from flask import Blueprint, request, jsonify
from services.usuario_service import UsuarioService
from services.chamado_service import ChamadoService

usuario_bp = Blueprint("usuarios", __name__)

# GET /usuarios
@usuario_bp.route("/usuarios", methods=["GET"])
def listar_usuarios():
    usuarios = UsuarioService.listar()
    return jsonify([u.to_dict() for u in usuarios])

# POST /usuarios
@usuario_bp.route("/usuarios", methods=["POST"])
def cadastrar_usuario():
    dados = request.json
    resposta, status = UsuarioService.cadastrar(dados)
    return jsonify(resposta), status

# PUT /usuarios/<id>
@usuario_bp.route("/usuarios/<int:id>", methods=["PUT"])
def atualizar_usuario(id):
    dados = request.json
    resposta, status = UsuarioService.atualizar(id, dados)
    return jsonify(resposta), status

# DELETE /usuarios/<id>
@usuario_bp.route("/usuarios/<int:id>", methods=["DELETE"])
def excluir_usuario(id):
    resposta, status = UsuarioService.excluir(id)
    return jsonify(resposta), status

# GET /usuarios/<id>/chamados
@usuario_bp.route("/usuarios/<int:id>/chamados", methods=["GET"])
def listar_chamados_usuario(id):
    usuario = UsuarioService.buscar_por_id(id)
    if not usuario:
        return jsonify({"erro": "Usuário não encontrado."}), 404
    return jsonify([c.to_dict() for c in usuario.chamados])

# GET /estatisticas
@usuario_bp.route("/estatisticas", methods=["GET"])
def estatisticas():
    return jsonify(ChamadoService.estatisticas())