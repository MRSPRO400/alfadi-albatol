from app import app
from models import db, Admin

from werkzeug.security import generate_password_hash

with app.app_context():

    admin = Admin(
        username="admin",
        password=generate_password_hash("123456")
    )

    db.session.add(admin)

    db.session.commit()

    print("Admin Created")