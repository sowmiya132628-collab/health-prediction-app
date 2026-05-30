# 🏥 Health Prediction Application

## 📌 Overview

Health Prediction Application is a Flask-based web application developed to manage patient health records and predict possible health risks using Machine Learning.

The system allows users to perform complete CRUD (Create, Read, Update, Delete) operations on patient records while automatically generating health predictions based on blood test values such as Glucose, Haemoglobin, and Cholesterol.

This project was developed as part of an AI/ML Developer assessment task.

---

## 🚀 Features

### Patient Management

* Add new patient records
* View patient records
* Update patient information
* Delete patient records

### AI/ML Prediction

* Predict possible health risks using Machine Learning
* Automatically generate remarks based on blood test results

### Input Validation

* Email format validation
* Date of birth validation
* Numeric validation for medical values

### Dashboard

* Total Patients Count
* Healthy Patients Count
* Diabetes Risk Count
* Anemia Risk Count
* Heart Disease Risk Count

### Search Functionality

* Search patient records quickly

### Persistent Storage

* SQLite Database integration
* Data remains available after application restart

---

## 🛠 Technology Stack

### Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript

### Backend

* Python
* Flask
* Flask-SQLAlchemy

### Database

* SQLite

### Machine Learning

* Scikit-Learn
* Random Forest Classifier
* Joblib

### Data Processing

* Pandas
* NumPy

---

## 📂 Project Structure

```text
health_prediction_app/
│
├── app.py
├── requirements.txt
├── README.md
│
├── model/
│   ├── health_data.csv
│   ├── train_model.py
│   └── health_model.pkl
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── index.html
│   ├── add_patient.html
│   └── edit_patient.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── instance/
│   └── patients.db
│
└── screenshots/
```

---

## 🤖 Machine Learning Model

The application uses a Random Forest Classifier to predict possible health risks.

### Input Features

* Glucose
* Haemoglobin
* Cholesterol

### Prediction Categories

* Healthy
* Diabetes Risk
* Anemia Risk
* Heart Disease Risk

### Model Training

The model was trained using health-related patient datasets and saved using Joblib for deployment within the Flask application.

---

## 🔄 Application Workflow

1. User enters patient information.
2. System validates the inputs.
3. Blood test values are processed.
4. Machine Learning model generates prediction.
5. Prediction result is stored in the Remarks field.
6. Patient record is saved to the database.
7. User can view, update, or delete records.

---

## 📋 Patient Information Fields

The application stores the following information:

| Field         | Description             |
| ------------- | ----------------------- |
| Full Name     | Patient Name            |
| Date of Birth | Patient DOB             |
| Email Address | Patient Email           |
| Glucose       | Blood Glucose Level     |
| Haemoglobin   | Haemoglobin Level       |
| Cholesterol   | Cholesterol Level       |
| Remarks       | AI Generated Prediction |

---

## 🔧 Installation Guide

### Clone Repository

```bash
git clone https://github.com/your-username/health-prediction-app.git
```

### Navigate to Project Folder

```bash
cd health-prediction-app
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## 🗄 Database

The application uses SQLite database for storing patient records.

Benefits:

* Lightweight
* Easy to configure
* No additional server required
* Suitable for small and medium-scale applications

---

## ✅ CRUD Operations

### Create

Add a new patient record.

### Read

Display all patient records.

### Update

Modify existing patient information.

### Delete

Remove patient records from the system.

---

## ✔ Input Validation

The application performs the following validations:

* Email must be in valid format
* Date of Birth cannot be a future date
* Glucose must be numeric
* Haemoglobin must be numeric
* Cholesterol must be numeric
* Required fields cannot be empty

---

## 📸 Application Screenshots

### 🏠 Home Dashboard (Patient Records - CRUD Read)
<img src="screenshots/home.png" width="900"/>

---

### 👥 Patient Records Table
Displays all stored patient data with options to edit or delete records.
<img src="screenshots/patient_records.png" width="900"/>

---

### ➕ Add Patient (Create Operation)
Form to add new patient details with validation and ML prediction.
<img src="screenshots/add_patient.png" width="900"/>

---

### ✏️ Edit Patient (Update Operation)
Pre-filled form allowing modification of existing patient data.
<img src="screenshots/edit_patient.png" width="900"/>

---

### 🧠 AI Prediction Result
Shows machine learning generated health risk in the "Remarks" field.
<img src="screenshots/prediction_result.png" width="900"/>

---

### 📊 Analytics Dashboard
Interactive Plotly charts showing disease distribution and health trends.
<img src="screenshots/analytics_dashboard.png" width="900"/>

---

### 📡 API Response (JSON Output)
REST API output showing patient data in JSON format.
<img src="screenshots/api_response.png" width="900"/>

## 🎯 Assessment Requirements Mapping

| Requirement                    | Status      |
| ------------------------------ | ----------- |
| CRUD Operations                | ✅ Completed |
| User-Friendly Interface        | ✅ Completed |
| Data Validation                | ✅ Completed |
| Persistent Storage             | ✅ Completed |
| AI/ML Prediction               | ✅ Completed |
| GitHub Repository Organization | ✅ Completed |

---

## 🔒 Security Notes

* No API keys stored in repository
* No passwords stored in source code
* Sensitive configuration files excluded
* User input validation implemented

---

## 🚀 Future Enhancements

* External Health API Integration
* User Authentication & Authorization
* PDF Report Generation
* Email Notifications
* Health Analytics Dashboard
* Cloud Deployment (AWS/Azure)
* REST API Support

---

## 👩‍💻 Author

**Sowmiya**

Junior AI/ML Developer Assessment Project

Built using Python, Flask, SQLite, and Machine Learning.
