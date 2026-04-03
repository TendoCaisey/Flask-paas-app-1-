import os
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database config from environment variable
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///local.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    course = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {'id': self.id, 'name': self.name, 'course': self.course}

# Home route
@app.route('/')
def home():
    return '''
    <html>
      <body style="font-family:Arial; text-align:center; margin-top:80px;">
        <h1>Flask PaaS App on Railway</h1>
        <p>Deployed using Docker + Railway + PostgreSQL</p>
        <h3>API Endpoints:</h3>
        <ul style="list-style:none;">
          <li>GET /students - List all students</li>
          <li>POST /students - Add a student</li>
          <li>PUT /students/id - Update a student</li>
          <li>DELETE /students/id - Delete a student</li>
        </ul>
      </body>
    </html>
    '''

# CREATE - Add a student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    student = Student(name=data['name'], course=data['course'])
    db.session.add(student)
    db.session.commit()
    return jsonify(student.to_dict()), 201

# READ - Get all students
@app.route('/students', methods=['GET'])
def get_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students])

# UPDATE - Update a student
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    student = Student.query.get_or_404(id)
    data = request.get_json()
    student.name = data.get('name', student.name)
    student.course = data.get('course', student.course)
    db.session.commit()
    return jsonify(student.to_dict())

# DELETE - Delete a student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({'message': 'Student deleted'})

# Create tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
