from flask import Blueprint, jsonify 

sale_bp = Blueprint("sales", __name__)

@sale_bp.route("/")
def list_sales():
    return jsonify({"message": "Lista de ventas"})

