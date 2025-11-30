from flask import Flask 
from flask_sqlalchemy import SQLAlchemy 
from flask_migrate import Migrate 

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    # Inicializar DB & Migraciones 
    db.init_app(app) 
    Migrate(app, db) 

    # Importar modelos 
    from models.user import User
    from models.product import Product 
    from models.sale import Sale 

    # Registrar rutas 
    from routes.user_routes import user_bp 
    from routes.product_routes import product_bp 
    from routes.sale_routes import sale_bp 

    app.register_blueprint(user_bp, url_prefix='/users')
    app.register_blueprint(product_bp, url_prefix='/products')
    app.register_blueprint(sale_bp, url_prefix='/sales')

    @app.route("/")
    def home():
        return "API funcionando"

    return app 


if __name__ == "__main__":
    app = create_app() 
    app.run(debug=True)



