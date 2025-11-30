from datetime import datetime 
from app import db 

class Sale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("product.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False) 
    data = db.Column(db.DateTime, default=datetime.utcnow) 

    product = db.relationship("Product", backref="sales")

