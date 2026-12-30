# Django Todo App

A feature-rich Todo Application built using Python and Django. This project helps users manage daily tasks with priority levels, due dates, search, filtering, and progress tracking.

## Features

- Create new tasks
- View all tasks
- Edit existing tasks
- Delete tasks
- Mark tasks as completed or pending
- Search tasks by title and description
- Filter tasks by completion status
- Filter tasks by priority
- Set task priority (Low, Medium, High)
- Add task descriptions and due dates
- Dashboard with task statistics and progress percentage
- Form validation and error messages
- Automated tests

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Git and GitHub

## Project Structure

```text
todo_project/
│
├── config/
├── todos/
│   ├── migrations/
│   ├── static/
│   │   └── todos/
│   │       ├── css/
│   │       └── js/
│   ├── templates/
│   │   └── todos/
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rishabh-singh-developer/django-todo-app.git
```

### 2. Open the project directory

```bash
cd django-todo-app
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

### 8. Open the application

Visit:

http://127.0.0.1:8000/todos/

## Run Tests

Run the automated tests using:

```bash
python manage.py test todos
```

## Database

This project uses SQLite as its development database.

## Future Improvements

- User registration and authentication
- User-specific task management
- REST API using Django REST Framework
- PostgreSQL database integration
- Cloud deployment

## Author

**Rishabh Singh**

GitHub: https://github.com/rishabh-singh-developer

## License

This project is available for learning and educational purposes.