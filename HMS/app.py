from flask import Flask,render_template,request,flash,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.secret_key = "your_secret_key"

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///hms.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db=SQLAlchemy(app)

class Patients(db.Model):
    Id=db.Column(db.Integer,primary_key=True)
    Name=db.Column(db.String(20),nullable=False)
    Age=db.Column(db.Integer)
    Gender=db.Column(db.String(10))
    Contact=db.Column(db.String(15))
    doctor_id=db.Column(db.Integer,db.ForeignKey('doctors.Id'))
    doctor = db.relationship('Doctors', backref='patients', lazy=True)

class Doctors(db.Model):
    Id=db.Column(db.Integer,primary_key=True)
    Name=db.Column(db.String(20),nullable=False)
    Gender=db.Column(db.String(10))
    Contact=db.Column(db.String(15))
    Specialization=db.Column(db.String(10))
    # patient_id = db.Column(db.Integer, db.ForeignKey('patients.Id'))
    # patient = db.relationship('Patients', backref='doctors', lazy=True)


class Appointments(db.Model):
    Id=db.Column(db.Integer,primary_key=True)
    patient_name = db.Column(db.String(50))
    # patient_name=db.Column(db.Integer,db.ForeignKey('patients.Id'))
    doctor_id=db.Column(db.Integer,db.ForeignKey('doctors.Id'))
    date=db.Column(db.String(10))
    status=db.Column(db.String(10),default='Pending')
    # patient = db.relationship('Patients', backref='appointments')
    doctor = db.relationship('Doctors', backref='appointments')

with app.app_context():
        db.create_all()

@app.route('/',methods=['GET','POST'])
def login():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']

        if username=="admin" and password=="admin123":
            flash("Login successfull",'Success')
            return redirect(url_for('dashboard',username=username))
        else:
           flash("Invalid credentials",'Danger')
           return redirect(url_for('login'))       
    return render_template("login.html")

@app.route('/dashboard/<username>')
def dashboard(username):
       return render_template("dashboard.html",user=username)


@app.route('/add_patients',methods=['GET','POST'])
def add_patients():
    if request.method=='POST':
        #  Id=request.form['id']
         Name=request.form['name']
         Age=request.form['age']
         Gender=request.form['gender']
         Contact=request.form['contact']
         doctor_id=request.form['doctor_id']
         new_patient=Patients(Name=Name,Age=Age,Gender=Gender,Contact=Contact,  doctor_id= doctor_id)
         db.session.add(new_patient)
         db.session.commit()
         flash("Added new patient",'success')
         return redirect(url_for('patients'))
    doctors=Doctors.query.all()
    return render_template('add_patients.html',doctors=doctors)

@app.route('/add_doctors',methods=['GET','POST'])
def add_doctors():
     if request.method=='POST':
          dr_name=request.form['name']
          Gender=request.form['gender']
          Contact=request.form['contact']
          Specialization=request.form['spc']
        #   patient_id=request.form['patient_id']
          new_dr=Doctors(Name=dr_name,Gender=Gender,Contact=Contact,Specialization=Specialization)
          db.session.add(new_dr)
          db.session.commit()
          flash("Added doctor",'Success')
          return redirect(url_for('add_doctors'))
     return render_template('add_doctors.html')

@app.route('/add_appointments',methods=['GET','POST'])
def add_appointments():
   if request.method=='POST':
        patient_name=request.form['patient_name']
        doctor_id=int(request.form['doctor_id'])
        date=request.form['date']
        status=request.form['status']
        
        new_app=Appointments(patient_name=patient_name,doctor_id=doctor_id,date=date,status=status)
        db.session.add(new_app)
        db.session.commit()
        flash("Appointment added",'Success')
        return redirect(url_for('appointments'))
   doctors=Doctors.query.all()
#    patients = Patients.query.all()
   return render_template('add_appointments.html',doctors=doctors)

@app.route('/appointments')
def appointments():
     appointments=Appointments.query.all()
     return render_template('appointments.html',new_apt=appointments)

@app.route('/patients')
def patients():
     all_patients=Patients.query.all()
     return render_template("patients.html",new=all_patients)

@app.route('/doctors')
def doctors():
     all_doctors=Doctors.query.all()
     return render_template("doctors.html",new=all_doctors)


if __name__=="__main__":
    app.run(debug=True)