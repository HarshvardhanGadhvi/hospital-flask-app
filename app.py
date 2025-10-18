"""
Lifeline Hospital Management System
Flask web application to manage patients, doctors, and appointments.
"""
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# --- Database Connection Function ---
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="your_username",     # the username you have
        passwd="your_password",   # the password you have
        database="my_hospitals" # change it to whatever name you want for the database
    )

# --- Home Route ---
@app.route('/')
def home():
    return render_template('index.html')

# --- Display Patients ---
@app.route('/patients')
def patients():
    con = get_db_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM patients")
    data = cur.fetchall()
    con.close()
    return render_template('patients.html', patients=data)

# --- Display Doctors ---
@app.route('/doctors')
def doctors():
    con = get_db_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM doctors")
    data = cur.fetchall()
    con.close()
    return render_template('doctors.html', doctors=data)

# --- Display Appointments ---
@app.route('/appointments')
def appointments():
    con = get_db_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM appointments")
    data = cur.fetchall()
    con.close()
    return render_template('appointments.html', appointments=data)

# --- Add Patient ---
@app.route('/add_patient', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        pid = request.form['pid']
        pname = request.form['pname']
        age = request.form['age']
        pcell = request.form['pcell']
        con = get_db_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO patients (pid, pname, age, pcell) VALUES (%s, %s, %s, %s)", (pid, pname, age, pcell))
        con.commit()
        con.close()
        return redirect(url_for('patients'))
    return render_template('add_patient.html')



# --- Add Doctor ---
@app.route('/add_doctors', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        pid = request.form['did']
        pname = request.form['dname']
        dspecialization = request.form['ddept']
        age = request.form['dage']
        dsalary = request.form['dsalary']
        con = get_db_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO doctors (did, dname, specialisation, age, monthly_salary) VALUES (%s, %s, %s, %s, %s)", (pid, pname, dspecialization, age, dsalary))
        con.commit()
        con.close()
        return redirect(url_for('doctors'))
    return render_template('add_doctors.html')



# --- Add Appointment ---
@app.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    if request.method == 'POST':
        aid = request.form['aid']
        pid = request.form['pid']
        did = request.form['did']
        fees = request.form['fees']
        date = request.form['date']
        con = get_db_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO appointments (tid, pid, did, fees, Adate) VALUES (%s, %s, %s, %s, %s)", (aid, pid, did, fees, date))
        con.commit()
        con.close()
        return redirect(url_for('appointments'))
    return render_template('add_appointment.html')

if __name__ == '__main__':
 app.run(host="0.0.0.0", port=5000, debug=True)