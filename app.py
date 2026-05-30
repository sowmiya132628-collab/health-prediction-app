from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import re
import joblib
import plotly.express as px
import pandas as pd

app = Flask(__name__)

app.secret_key = "health_secret"

# DATABASE CONFIGURATION

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///patients.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# LOAD ML MODEL

model = joblib.load('model/health_model.pkl')

# DATABASE MODEL

class Patient(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(100), nullable=False)

    dob = db.Column(db.String(20), nullable=False)

    email = db.Column(db.String(100), nullable=False)

    glucose = db.Column(db.Float, nullable=False)

    haemoglobin = db.Column(db.Float, nullable=False)

    cholesterol = db.Column(db.Float, nullable=False)

    remarks = db.Column(db.String(200))

# HOME PAGE
@app.route('/')
def index():

    search = request.args.get('search')
    filter_type = request.args.get('filter')

    patients = Patient.query

    # SEARCH
    if search:
        patients = patients.filter(
            Patient.full_name.contains(search)
        )

    # FILTERS
    if filter_type == "healthy":
        patients = patients.filter_by(
            remarks="Healthy"
        )

    elif filter_type == "diabetes":
        patients = patients.filter_by(
            remarks="Diabetes Risk"
        )

    elif filter_type == "anemia":
        patients = patients.filter_by(
            remarks="Anemia Risk"
        )

    elif filter_type == "heart":
        patients = patients.filter_by(
            remarks="Heart Disease Risk"
        )

    elif filter_type == "critical":
        patients = patients.filter(
            Patient.remarks.in_([
                "Diabetes Risk",
                "Heart Disease Risk"
            ])
        )

    patients = patients.all()

    # DASHBOARD COUNTS
    total_patients = Patient.query.count()

    healthy_count = Patient.query.filter_by(
        remarks="Healthy"
    ).count()

    diabetes_count = Patient.query.filter_by(
        remarks="Diabetes Risk"
    ).count()

    anemia_count = Patient.query.filter_by(
        remarks="Anemia Risk"
    ).count()

    heart_count = Patient.query.filter_by(
        remarks="Heart Disease Risk"
    ).count()

    critical_cases = diabetes_count + heart_count

    return render_template(
        'index.html',
        patients=patients,
        total_patients=total_patients,
        healthy_count=healthy_count,
        diabetes_count=diabetes_count,
        anemia_count=anemia_count,
        heart_count=heart_count,
        critical_cases=critical_cases
    )
# ADD PATIENT

@app.route('/add', methods=['GET', 'POST'])
def add_patient():

    if request.method == 'POST':

        try:

            full_name = request.form['full_name']

            dob = request.form['dob']

            email = request.form['email']

            glucose = float(request.form['glucose'])

            haemoglobin = float(request.form['haemoglobin'])

            cholesterol = float(request.form['cholesterol'])

            # EMAIL VALIDATION

            pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

            if not re.match(pattern, email):

                flash("Invalid Email Address", "danger")

                return redirect('/add')

            # DATE VALIDATION

            dob_date = datetime.strptime(dob, "%Y-%m-%d")

            if dob_date > datetime.today():

                flash("DOB cannot be future date", "danger")

                return redirect('/add')

            # ML PREDICTION

            prediction = model.predict([
                [glucose, haemoglobin, cholesterol]
            ])

            remarks = prediction[0]

            # SAVE PATIENT

            patient = Patient(
                full_name=full_name,
                dob=dob,
                email=email,
                glucose=glucose,
                haemoglobin=haemoglobin,
                cholesterol=cholesterol,
                remarks=remarks
            )

            db.session.add(patient)

            db.session.commit()

            flash("Patient Added Successfully", "success")

            return redirect('/')

        except ValueError:

            flash("Blood values must be numeric", "danger")

            return redirect('/add')

    return render_template('add.html')

# EDIT PATIENT

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):

    patient = Patient.query.get_or_404(id)

    if request.method == 'POST':

        patient.full_name = request.form['full_name']

        patient.dob = request.form['dob']

        patient.email = request.form['email']

        patient.glucose = float(request.form['glucose'])

        patient.haemoglobin = float(request.form['haemoglobin'])

        patient.cholesterol = float(request.form['cholesterol'])

        # ML PREDICTION

        prediction = model.predict([
            [
                patient.glucose,
                patient.haemoglobin,
                patient.cholesterol
            ]
        ])

        patient.remarks = prediction[0]

        db.session.commit()

        flash("Patient Updated Successfully", "success")

        return redirect('/')

    return render_template('edit.html', patient=patient)

# DELETE PATIENT

@app.route('/delete/<int:id>')
def delete_patient(id):

    patient = Patient.query.get_or_404(id)

    db.session.delete(patient)

    db.session.commit()

    flash("Patient Deleted Successfully", "success")

    return redirect('/')
@app.route('/dashboard')
def dashboard():

    patients = Patient.query.all()

    data = [{
        "name": p.full_name,
        "glucose": p.glucose,
        "haemoglobin": p.haemoglobin,
        "cholesterol": p.cholesterol,
        "remarks": p.remarks if p.remarks else "No Data"
    } for p in patients]

    df = pd.DataFrame(data)

    # FORCE CLEAN DATA (THIS FIXES ALL PIE ERRORS)
    df["remarks"] = df["remarks"].fillna("No Data")

    if df.empty:
        df = pd.DataFrame({
            "glucose": [0],
            "haemoglobin": [0],
            "cholesterol": [0],
            "remarks": ["No Data"]
        })

    # ---------------- PIE CHART ----------------
    fig1 = px.pie(
        df,
        names="remarks",
        title="Disease Risk Distribution",
        template="plotly_dark",
        hole=0.5
    )

    fig1.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(line=dict(color="#000000", width=2))
    )

    fig1.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )

    graph1 = fig1.to_html(full_html=False)

    # ---------------- SCATTER ----------------
    fig2 = px.scatter(
        df,
        x="glucose",
        y="cholesterol",
        color="remarks",
        title="Glucose vs Cholesterol Risk Mapping",
        template="plotly_dark"
    )

    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )

    graph2 = fig2.to_html(full_html=False)

    # ---------------- HISTOGRAM ----------------
    fig3 = px.histogram(
        df,
        x="haemoglobin",
        color="remarks",
        title="Hemoglobin Distribution",
        template="plotly_dark"
    )

    fig3.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )

    graph3 = fig3.to_html(full_html=False)

    return render_template(
        "dashboard.html",
        graph1=graph1,
        graph2=graph2,
        graph3=graph3,
        total_patients=Patient.query.count(),
    healthy_count=Patient.query.filter_by(remarks="Healthy").count(),
    diabetes_count=Patient.query.filter_by(remarks="Diabetes Risk").count(),
    heart_count=Patient.query.filter_by(remarks="Heart Disease Risk").count()
    )
from flask import jsonify

@app.route('/api/patients', methods=['GET'])
def get_patients_api():

    patients = Patient.query.all()

    data = [{
        "id": p.id,
        "full_name": p.full_name,
        "dob": p.dob,
        "email": p.email,
        "glucose": p.glucose,
        "haemoglobin": p.haemoglobin,
        "cholesterol": p.cholesterol,
        "remarks": p.remarks
    } for p in patients]

    return jsonify({
        "status": "success",
        "count": len(data),
        "data": data
    })
# MAIN

if __name__ == '__main__':

    with app.app_context():

        db.create_all()

    app.run(debug=True)