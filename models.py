from extensions import db
import datetime

class Donor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    donor_name = db.Column(db.String(100), nullable=False)
    village_town = db.Column(db.String(100))
    phone_no = db.Column(db.String(15))
    whatsapp_no = db.Column(db.String(15))
    email = db.Column(db.String(100))
    district = db.Column(db.String(100))
    area_code = db.Column(db.String(20))
    donations = db.relationship('Donation', backref='donor', lazy=True)

class Donation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey('donor.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    donation_date = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    collector_name = db.Column(db.String(100))

class Log(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    action = db.Column(db.String(50))
    details = db.Column(db.String(200))
