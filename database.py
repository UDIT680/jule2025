import os
from app import app, db
from models import Donor, Donation, Log

# Ensure the instance folder exists
try:
    os.makedirs(app.instance_path)
except OSError:
    pass

with app.app_context():
    db.create_all()
    print("Database created successfully.")
