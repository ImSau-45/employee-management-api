
from flask import Flask, request
import re
from models import db, Employee
from sqlalchemy.exc import IntegrityError

app = Flask(__name__)

# Configure SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employees.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()

def validate_employee(data):

    required_fields = ['name', 'email', 'department', 'salary']

    for field in required_fields:
        if field not in data or data[field] is None:
            return f"{field} is required"

    # Validate name
    if not isinstance(data['name'], str) or not data['name'].strip():
        return "Name cannot be empty"

    # Validate email
    email_pattern = r'^[\w.-]+@[\w.-]+\.\w+$'

    if not isinstance(data['email'], str) or not re.match(email_pattern, data['email']):
        return "Invalid email format"

    # Validate department
    if not isinstance(data['department'], str) or not data['department'].strip():
        return "Department cannot be empty"

    # Validate salary
    if isinstance(data['salary'], bool) or not isinstance(data['salary'], (int, float)):
        return "Salary must be a number"

    if data['salary'] < 0:
        return "Salary cannot be negative"

    return None

@app.route('/employees', methods=['POST'])
def add_employee():

    data = request.get_json()

    # Check whether JSON data is provided
    if not data:
        return {"error": "Request body must contain JSON data"}, 400

        # Validate employee data
    error = validate_employee(data)

    if error:
        return {"error": error}, 400

    # Create employee object
    employee = Employee(
        name=data['name'],
        email=data['email'],
        department=data['department'],
        salary=data['salary']
    )

    # Save employee to database
    try:
        db.session.add(employee)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()
        return {"error": "Email already exists"}, 409

    return {
        "message": "Employee added successfully",
        "employee": {
            "id": employee.id,
            "name": employee.name,
            "email": employee.email,
            "department": employee.department,
            "salary": employee.salary
        }
    }, 201

@app.route('/employees', methods=['GET'])
def get_employees():

    employees = Employee.query.all()

    employee_list = []

    for employee in employees:
        employee_list.append({
            "id": employee.id,
            "name": employee.name,
            "email": employee.email,
            "department": employee.department,
            "salary": employee.salary
        })

    return {
        "employees": employee_list
    }, 200

@app.route('/employees/<int:employee_id>', methods=['GET'])
def get_employee(employee_id):

    employee = db.session.get(Employee, employee_id)

    # Check whether employee exists
    if employee is None:
        return {"error": "Employee not found"}, 404

    return {
        "id": employee.id,
        "name": employee.name,
        "email": employee.email,
        "department": employee.department,
        "salary": employee.salary
    }, 200

@app.route('/employees/<int:employee_id>', methods=['PUT'])
def update_employee(employee_id):

    employee = db.session.get(Employee, employee_id)

    # Check whether employee exists
    if employee is None:
        return {"error": "Employee not found"}, 404

    data = request.get_json()

    if not data:
        return {"error": "Request body must contain JSON data"}, 400

    # Validate employee data
    error = validate_employee(data)

    if error:
        return {"error": error}, 400

    # Update employee details
    employee.name = data['name']
    employee.email = data['email']
    employee.department = data['department']
    employee.salary = data['salary']

    try:
        db.session.commit()

    except IntegrityError:
        db.session.rollback()
        return {"error": "Email already exists"}, 409

    return {
        "message": "Employee updated successfully",
        "employee": {
            "id": employee.id,
            "name": employee.name,
            "email": employee.email,
            "department": employee.department,
            "salary": employee.salary
        }
    }, 200

@app.route('/employees/<int:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):

    employee = db.session.get(Employee, employee_id)

    # Check whether employee exists
    if employee is None:
        return {"error": "Employee not found"}, 404

    db.session.delete(employee)
    db.session.commit()

    return {
        "message": "Employee deleted successfully"
    }, 200

@app.route('/')
def home():
    return {"message": "Employee Management API is running!"}


if __name__ == '__main__':
    app.run(debug=True)
