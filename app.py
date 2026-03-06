from flask import Flask, render_template, request, redirect, session, url_for
from flask_sqlalchemy import SQLAlchemy
import re
import random

app = Flask(__name__)
app.secret_key = "mysecretkey123"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Hospital(db.Model):
    hospital_id = db.Column(db.String(100), primary_key=True)
    password = db.Column(db.String(100))

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    disease = db.Column(db.String(100))

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login",methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = Hospital.query.filter_by(hospital_id=username).first()

        if user and user.password == password:
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            return "Invalid credentials!"

    return render_template("login.html")

import re

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        contact = request.form['contact']
        password = request.form['password']

        

        new_user = Hospital(hospital_id=username, password=password)
        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for('login'))

    return render_template("register.html")

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template('dashboard.html')
    else:
        return redirect(url_for('login'))  

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login')) 

@app.route('/add_patient', methods=['GET','POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        disease = request.form['disease']

        new_patient = Patient(name=name, age=age, disease=disease)
        db.session.add(new_patient)
        db.session.commit()

        return "Patient added successfully!"

    return render_template('add_patient.html')

@app.route('/patients')
def patients():
    all_patients = Patient.query.all()
    return render_template('patients.html', patients=all_patients)

@app.route('/delete/<int:id>')
def delete(id):
    patient = Patient.query.get(id)
    db.session.delete(patient)
    db.session.commit()
    return redirect('/patients')
    
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)