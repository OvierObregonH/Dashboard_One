from flask import Blueprint, jsonify 
from models.user import User 

user_bp = Blueprint("user", __name__)

@user_bp.route("/")
def list_users():
    return jsoify({"message": "lista de usuarios"})


