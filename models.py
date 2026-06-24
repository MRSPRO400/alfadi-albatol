from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Admin(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )


class Product(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(200), nullable=False)

    description = db.Column(db.Text)

    image = db.Column(db.String(500))

    category = db.Column(db.String(100))

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

class Wishlist(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    product_id = db.Column(db.Integer, db.ForeignKey('product.id'))

    ip_address = db.Column(db.String(100))    

class GoldPrice(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    gold24 = db.Column(db.Float, default=7400)

    gold21 = db.Column(db.Float, default=6475)

    gold18 = db.Column(db.Float, default=5550)

    pound = db.Column(db.Float, default=51800)