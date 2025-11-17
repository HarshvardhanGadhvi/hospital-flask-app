# Lifeline Hospital Management System

A modern, responsive **Flask web application** for managing hospital data including patients, doctors, and appointments. Built with Python, Flask, MySQL, Bootstrap, and Bootstrap Icons.  

This project demonstrates CRUD operations, templating with Jinja2, and a polished frontend using Bootstrap.

---

## 🌟 Features

- **Patient Management**  
  - Add, view, and manage patient records  
  - Stores ID, name, age, and contact number  

- **Doctor Management**  
  - Add, view, and manage doctor records  
  - Stores ID, name, specialization, age, and salary  

- **Appointment Management**  
  - Schedule new appointments  
  - View all appointments with patient & doctor details  

- **Modern UI**  
  - Bootstrap 5 styling  
  - Responsive tables and forms  
  - Buttons enhanced with **Bootstrap Icons**  

- **Local Network Support**  
  - Can be accessed by other devices in the same LAN  

---

## 📁 Project Structure
```bash
Hospital_App/
│
├─ app.py # Main Flask application
├─ requirements.txt # Python dependencies
├─ templates/ # HTML templates
│ ├─ base.html
│ ├─ patients.html
│ ├─ doctors.html
│ ├─ appointments.html
│ ├─ add_patient.html
│ ├─ add_doctor.html
│ └─ add_appointment.html
├─ static/ # CSS, JS, images
│ └─ style.css
└─ README.md
```

---

## 💻 Installation & Setup

1. **Clone the repository:**

```bash
git clone https://github.com/HarshvardhanGadhvi/hospital-flask-app.git
cd hospital-flask-app

    Create a virtual environment (recommended):

python3 -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

2. Install dependencies:

```
pip install -r requirements.txt
```
3. Set up your MySQL database

```
CREATE DATABASE my_hospitals;
```

4. Update app.py with your MySQL credentials if necessary:

```
mycon = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="yourpassword",
    database="my_hospitals"
)
```

5. Run the app:

```
flask run
```

Or if you want to access it from other devices on your LAN:

```
flask run --host=0.0.0.0 --port=5000
```
Then open in browser:

http://localhost:5000

or on other devices in LAN

http://```<your-local-ip>```:5000

## 📌 Dependencies

    Python 3.x

    Flask

    mysql-connector-python

    Bootstrap 5

    Bootstrap Icons

## ⚡ Usage

    Navigate to the home page → choose View Patients/Doctors/Appointments

    Add new records using the “Add” buttons on each view page

    View all records in responsive tables

## 👤 Author

Harshvardhan Gadhvi

Github

https://github.com/HarshvardhanGadhvi
