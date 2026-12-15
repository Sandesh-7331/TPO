# Student CRUD API

A simple REST API built using **Python, Django, and Django REST Framework** to manage student records. This project demonstrates CRUD (Create, Read, Update, Delete) operations through RESTful API endpoints.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite3
- Postman (API Testing)

## Features

- Add new student records
- View all students
- Retrieve a student by ID
- Update existing student details
- Delete student records
- RESTful API architecture

## Student Fields

| Field | Description |
|---|---|
| roll_no | Student roll number |
| name | Student name |
| std | Student standard/class |
| marks | Student marks |

## Project Structure

```text
student_crud/
│
├── manage.py
├── db.sqlite3
│
├── student_crud/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── students/
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    └── migrations/
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd student_crud
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate virtual environment**

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**5. Install dependencies**

```bash
pip install django djangorestframework
```

**6. Apply migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

**7. Run the development server**

```bash
python manage.py runserver
```

Server address:

`http://127.0.0.1:8000/`

## API Operations

The following are example REST endpoints. Adjust the paths to match your project's URL configuration.

| Method | Endpoint | Operation |
|---|---|---|
| GET | `/students/` | View all students |
| POST | `/students/` | Add a student |
| GET | `/students/<id>/` | View a student |
| PUT | `/students/<id>/` | Update a student |
| DELETE | `/students/<id>/` | Delete a student |

## Sample JSON Request

**Create Student (POST)**

```json
{
    "roll_no": 101,
    "name": "Aryan",
    "std": "BE IT",
    "marks": 85
}
```

**Sample Response**

```json
{
    "id": 1,
    "roll_no": 101,
    "name": "Aryan",
    "std": "BE IT",
    "marks": 85
}
```

## Testing

You can test the API using:

- Postman
- Browser (for browsable API)
- cURL

## Learning Outcomes

- Understanding Django REST Framework
- Implementing CRUD operations
- Working with serializers and models
- Understanding HTTP methods
- Building REST APIs using Python

## Author

**Aryan Rulekar**

GitHub: [Sandesh-7331](https://github.com/Sandesh-7331)

---

⭐ If you find this project useful, feel free to explore the repository!