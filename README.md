# Notely - Django Notetaking App

A simple yet elegant Django-based note-taking application with user authentication and note management features.

## Features

- User registration and authentication
- Create, read, update, and delete notes
- User profiles with profile picture support
- Responsive design with theme support
- Secure key management using JSON configuration

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd notetaking_app\ copy\ 2
```

### 2. Create and Activate a Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Security Keys

Create a `secrets.json` file in the project root directory with your Django secret key and other sensitive configurations:

```json
{
    "SECRET_KEY": "your-secret-key-here",
    "DEBUG": true,
    "ALLOWED_HOSTS": ["localhost", "127.0.0.1"]
}
```

**Important:** Add `secrets.json` to your `.gitignore` to prevent committing sensitive data.

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

## Running the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
notetaking_app/
├── notely/                          # Main Django app
│   ├── migrations/                  # Database migrations
│   ├── static/                      # Static files (CSS, JS)
│   │   └── notely/
│   │       ├── css/                # Stylesheets
│   │       └── js/                 # JavaScript files
│   ├── templates/                  # HTML templates
│   │   ├── notely/
│   │   │   ├── base.html          # Base template
│   │   │   ├── index.html         # Home page
│   │   │   ├── login.html         # Login page
│   │   │   ├── register.html      # Registration page
│   │   │   ├── profile.html       # User profile
│   │   │   ├── note_detail.html   # Note detail view
│   │   │   └── partials/          # Reusable template components
│   ├── admin.py                    # Django admin configuration
│   ├── forms.py                    # Form definitions
│   ├── models.py                   # Database models
│   ├── urls.py                     # App URL routing
│   └── views.py                    # View logic
├── notely_project/                 # Django project settings
│   ├── settings.py                 # Project settings
│   ├── urls.py                     # Project URL routing
│   ├── asgi.py                     # ASGI configuration
│   └── wsgi.py                     # WSGI configuration
├── media/                          # User-uploaded files
│   └── profile_pics/               # User profile pictures
├── manage.py                       # Django management script
├── db.sqlite3                      # SQLite database (local development)
├── secrets.json                    # Sensitive configuration (not in repo)
└── README.md                       # This file
```

## Common Django Commands

### Database Management

```bash
# Create migrations for changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# View migration status
python manage.py showmigrations
```

### User Management

```bash
# Create a superuser account
python manage.py createsuperuser

# Change user password
python manage.py changepassword username
```

### Development

```bash
# Start development server
python manage.py runserver

# Start on a different port
python manage.py runserver 8080

# Collect static files (for production)
python manage.py collectstatic
```

### Shell & Debugging

```bash
# Interactive Python shell with Django context
python manage.py shell

# Run tests
python manage.py test
```

## Admin Panel

Access the Django admin panel at:
```
http://127.0.0.1:8000/admin/
```

Log in with your superuser credentials.

## Usage

1. **Register**: Create a new account on the registration page
2. **Create Notes**: Navigate to the home page and create new notes
3. **Edit Notes**: Click on any note to view and edit its content
4. **Profile**: Update your profile picture and settings from the profile page
5. **Delete Notes**: Remove notes you no longer need

## Environment Variables

If you prefer using `.env` files, you can extend the `settings.py` to load from environment variables:

```python
import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
DEBUG = os.getenv('DEBUG', 'False') == 'True'
```

Create a `.env` file (also add to `.gitignore`):
```
SECRET_KEY=your-secret-key-here
DEBUG=True
```

## Security Notes

- **Never commit `secrets.json` or `.env` files** to version control
- Always keep sensitive keys and configuration files in `.gitignore`
- Use environment variables for production deployments
- Keep Django and all packages updated with `pip install --upgrade`

## Troubleshooting

### Migration Issues
```bash
# Reset migrations (development only)
rm notely/migrations/000*.py
python manage.py makemigrations
python manage.py migrate
```

### Static Files Not Loading
```bash
# Collect static files
python manage.py collectstatic --clear --noinput
```

### Database Errors
```bash
# Delete and recreate database (development only)
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Future Enhancements

- Add note sharing functionality
- Implement note categories/tags
- Add search feature
- Email notifications
- Export notes to PDF

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please open an issue on GitHub.

---

**Happy Note-Taking!** 📝
