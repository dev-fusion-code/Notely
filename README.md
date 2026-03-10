# 📝 Notely

A simple yet elegant Django-based note-taking application with user authentication and note management.

---

## ✨ Features
- ✅ User registration and authentication
- ✅ Create, read, update, and delete notes
- ✅ User profiles with profile picture upload
- ✅ Light/dark theme toggle
- ✅ Secure key management with JSON configuration

---

## 🔧 Installation

1️⃣ Clone the repository
```bash
git clone https://github.com/dev-fusion-code/Notely.git
cd Notely
```

2️⃣ Create a virtual environment
```bash
python3 -m venv venv
# For Windows:
venv\Scripts\activate
# For MacOS/Linux:
source venv/bin/activate
```

3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

4️⃣ Set up configuration (Optional but recommended)
Create a `secrets.json` file in the root directory:
```json
{
    "SECRET_KEY": "your-secret-key-here",
    "DEBUG": true,
    "ALLOWED_HOSTS": ["localhost", "127.0.0.1"]
}
```

5️⃣ Set up the database
```bash
python manage.py makemigrations
python manage.py migrate
```

6️⃣ Create a superuser
```bash
python manage.py createsuperuser
```

7️⃣ Run the server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`