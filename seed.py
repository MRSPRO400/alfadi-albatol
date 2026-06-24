from app import app
from models import db, Product

with app.app_context():

    product = Product(
        name="خاتم ملكي",
        description="خاتم فاخر",
        image="images/rings/test.jpg",
        category="rings"
    )

    db.session.add(product)

    db.session.commit()

    print("تمت الإضافة")