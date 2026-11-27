# Employee Management REST API

A RESTful API built using Python and Flask to manage employee records with SQLite database integration.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Thunder Client

## Features

- Add new employees.
- Retrieve all employees.
- Retrieve an employee by ID.
- Update employee details.
- Delete employee records.
- Validate employee input data.
- Prevent duplicate email addresses.
- Handle errors with appropriate HTTP status codes.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/employees` | Create a new employee |
| GET | `/employees` | Retrieve all employees |
| GET | `/employees/<id>` | Retrieve employee by ID |
| PUT | `/employees/<id>` | Update employee details |
| DELETE | `/employees/<id>` | Delete an employee |

## Employee Data Format

Example JSON request:

```json
{
  "name": "Rahul Sharma",
  "email": "rahul@example.com",
  "department": "Engineering",
  "salary": 45000
}
```

## HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Employee created |
| 400 | Invalid input |
| 404 | Employee not found |
| 409 | Duplicate email |

## Installation and Setup

1. Clone the repository:

```bash
git clone <your-repository-url>
```

2. Navigate into the project directory:

```bash
cd employee-management-api
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

The API will run at:

`http://127.0.0.1:5000`

## API Testing

All API endpoints were tested using Thunder Client in Visual Studio Code.

## Author

Saurabh Gaur