# Student CRUD API

A Django REST Framework API for creating, viewing, updating, and deleting student records.

## Requirements

- Python
- MySQL
- A MySQL database named `studentdb`

The project is configured to connect to MySQL on `localhost:3306`. Update the database name, user, password, host, and port in `student_crud/settings.py` to match your local setup. Do not commit real credentials.

Create the database in MySQL if it does not already exist:

```sql
CREATE DATABASE studentdb CHARACTER SET utf8mb4;
```

## Setup on Windows

Run these commands from the directory containing `manage.py`:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django djangorestframework mysqlclient
python manage.py migrate
python manage.py runserver
```

The development server is available at <http://127.0.0.1:8000/>.

To create an administrator account for Django's admin site:

```powershell
python manage.py createsuperuser
```

## API

The student endpoint is `/api/studentsApi/`.

| Method | URL | Action |
| --- | --- | --- |
| `GET` | `/api/studentsApi/` | List students |
| `POST` | `/api/studentsApi/` | Create a student |
| `GET` | `/api/studentsApi/{id}/` | Retrieve a student |
| `PUT` | `/api/studentsApi/{id}/` | Replace a student |
| `PATCH` | `/api/studentsApi/{id}/` | Update selected fields |
| `DELETE` | `/api/studentsApi/{id}/` | Delete a student |

Each student has these fields:

- `name` — string, up to 100 characters
- `email` — valid email address, unique
- `course` — string, up to 100 characters
- `age` — integer

Example request to create a student:

```powershell
curl.exe -X POST http://127.0.0.1:8000/api/studentsApi/ `
  -H "Content-Type: application/json" `
  -d '{"name":"Alex Smith","email":"alex@example.com","course":"Computer Science","age":20}'
```

The Django admin site is available at <http://127.0.0.1:8000/admin/>.
