
# Todo Application

A simple Todo Management Web Application built using Python and Django.

## Features

- User Registration
- User Login
- Add New Tasks
- Update Existing Tasks
- Delete Tasks
- Mark Tasks as Completed
- User-specific Task Management

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite Database

## Project Structure

```text
todo/
│
├── app/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── todo/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rohitkundal298-create/TODO-Project.git
```

### 2. Navigate to project folder

```bash
cd TODO-Project
```

### 3. Create virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Django

```bash
pip install django
```

### 6. Run migrations

```bash
python manage.py migrate
```

### 7. Start development server

```bash
python manage.py runserver
```

Open in browser:

http://127.0.0.1:8000/

## Author

Rohit Kumar
