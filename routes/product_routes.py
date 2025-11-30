from flask import Blueprint, jsonify 

product_bp = Blueprint, jsonify 

product_bp = Blueprint("products", __name__) 

@product_bp.route("/") 
def list_products():
    return jsonify({"message" : "Lista de productos"})

