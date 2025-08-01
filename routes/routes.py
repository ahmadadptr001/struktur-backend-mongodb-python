from flask import Blueprint, jsonify, request
from services.services import create, read, update, delete

bp = Blueprint("bp", __name__)


# default
@bp.route("/", methods=["GET"])
def index():
    return jsonify([{"status": 200, "message": "Silahkan ke endpoint create, read, update, delete"}])

# buat data
@bp.route("/create", methods=["POST"])
def createRoute():
    data = request.get_json()
    return jsonify(create(data))

# baca data
@bp.route("/read", methods=["GET"])
def readRoute():
    return jsonify(read())

# perbarui data
@bp.route("/update/<string:id>", methods=["PUT"])
def updateRoute(id):
    data = request.get_json()
    return jsonify(update())

# hapus data
@bp.route("/delete/<string:id>", methods=["DELETE"])
def deleteRoute(id):
    return jsonify(delete(id))