from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///healthcare.db'
db = SQLAlchemy(app)

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

@app.route('/api/patients')
def get_patients():
    patients = Patient.query.all()
    return jsonify([{'id': p.id, 'name': p.name} for p in patients])

@app.route('/api/doctors')
def get_doctors():
    return jsonify([{'id': 1, 'name': 'Dr. Smith'}])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
