from flask import Flask, render_template, request, redirect, url_for, jsonify
import datetime
from extensions import db
from models import Donor, Donation, Log

app = Flask(__name__, instance_relative_config=True)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////app/instance/donations.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

def add_log(action, details):
    new_log = Log(action=action, details=details)
    db.session.add(new_log)
    db.session.commit()

from datetime import date

@app.route('/')
def index():
    total_donors = Donor.query.count()
    total_donation_amount = db.session.query(db.func.sum(Donation.amount)).scalar()

    today = date.today()
    donations_today = Donation.query.filter(Donation.donation_date >= today).count()

    recent_donations = Donation.query.order_by(Donation.donation_date.desc()).limit(5).all()

    return render_template('index.html',
                           total_donors=total_donors,
                           total_donation_amount=total_donation_amount,
                           donations_today=donations_today,
                           recent_donations=recent_donations)

@app.route('/donors')
def donors_list():
    donors = Donor.query.all()
    return render_template('donors.html', donors=donors)

@app.route('/donors/add', methods=['GET', 'POST'])
def add_donor():
    if request.method == 'POST':
        new_donor = Donor(
            donor_name=request.form['donor_name'],
            village_town=request.form['village_town'],
            phone_no=request.form['phone_no'],
            whatsapp_no=request.form['whatsapp_no'],
            email=request.form['email'],
            district=request.form['district'],
            area_code=request.form['area_code']
        )
        db.session.add(new_donor)
        db.session.commit()
        add_log('Create', f"Added new donor: {new_donor.donor_name}")
        return redirect(url_for('donors_list'))
    return render_template('donor_form.html', donor=None)

@app.route('/donors/edit/<int:donor_id>', methods=['GET', 'POST'])
def edit_donor(donor_id):
    donor = Donor.query.get_or_404(donor_id)
    if request.method == 'POST':
        donor.donor_name = request.form['donor_name']
        donor.village_town = request.form['village_town']
        donor.phone_no = request.form['phone_no']
        donor.whatsapp_no = request.form['whatsapp_no']
        donor.email = request.form['email']
        donor.district = request.form['district']
        donor.area_code = request.form['area_code']
        db.session.commit()
        add_log('Update', f"Updated donor: {donor.donor_name}")
        return redirect(url_for('donors_list'))
    return render_template('donor_form.html', donor=donor)

@app.route('/donors/delete/<int:donor_id>')
def delete_donor(donor_id):
    donor = Donor.query.get_or_404(donor_id)
    donor_name = donor.donor_name
    db.session.delete(donor)
    db.session.commit()
    add_log('Delete', f"Deleted donor: {donor_name}")
    return redirect(url_for('donors_list'))

@app.route('/donations')
def donations_list():
    donations = Donation.query.all()
    return render_template('donations.html', donations=donations)

@app.route('/search_donors')
def search_donors():
    query = request.args.get('q', '')
    if query.isdigit():
        donors = Donor.query.filter(Donor.id == int(query)).all()
    else:
        donors = Donor.query.filter(Donor.donor_name.ilike(f'%{query}%')).all()

    results = [{'id': donor.id, 'name': donor.donor_name} for donor in donors]
    return jsonify(results)

@app.route('/donations/entry', methods=['GET', 'POST'])
def donation_entry():
    if request.method == 'POST':
        donor_id = request.form.get('donor_id')
        amount = request.form.get('amount')
        collector_name = request.form.get('collector_name')

        if not donor_id or not amount or not collector_name:
            # Handle error, maybe flash a message
            return redirect(url_for('donation_entry'))

        new_donation = Donation(
            donor_id=donor_id,
            amount=float(amount),
            collector_name=collector_name
        )
        db.session.add(new_donation)
        db.session.commit()
        add_log('Create', f"Added new donation of {amount} for donor ID {donor_id}")
        return redirect(url_for('donations_list'))

    return render_template('donation_form.html')

@app.route('/donations/edit/<int:donation_id>', methods=['GET', 'POST'])
def edit_donation(donation_id):
    donation = Donation.query.get_or_404(donation_id)
    if request.method == 'POST':
        donation.amount = float(request.form['amount'])
        donation.collector_name = request.form['collector_name']
        db.session.commit()
        add_log('Update', f"Updated donation ID {donation.id}")
        return redirect(url_for('donations_list'))
    return render_template('edit_donation.html', donation=donation)

@app.route('/donations/delete/<int:donation_id>')
def delete_donation(donation_id):
    donation = Donation.query.get_or_404(donation_id)
    db.session.delete(donation)
    db.session.commit()
    add_log('Delete', f"Deleted donation ID {donation.id}")
    return redirect(url_for('donations_list'))


@app.route('/logs')
def logs_list():
    logs = Log.query.order_by(Log.timestamp.desc()).all()
    return render_template('logs.html', logs=logs)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
