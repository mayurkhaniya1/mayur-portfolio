# Mayur Khaniya - AI Automation Portfolio Website

This is a premium startup-style portfolio website built with **Python Django**, **MySQL**, **Tailwind CSS v4**, and **JavaScript** for Mayur Khaniya. It features glassmorphism layouts, floating 3D elements, dynamic typing animations, an AJAX-powered scheduling calendar, a database-logged contact form, and an interactive conversational AI Chatbot widget.

---

## 🛠️ Technology Stack
- **Backend Framework**: Python Django v4.2+
- **Database**: MySQL (Production) & SQLite (Development fallbacks)
- **Frontend Framework**: Tailwind CSS v4 (via Play CDN for local plug-and-play, compile configurations provided for staging)
- **Icons**: Lucide Icons
- **Animation Core**: Custom CSS Keyframes & Tailwind transitions

---

## 📂 Project Organization Structure
```
portfolio/
│   manage.py
│   requirements.txt
│   schema.sql           # Raw MySQL schema tables setup
│   README.md
│   db.sqlite3           # Local testing file (auto-generated)
│
├───core/                # Settings, master URL routing, WSGI/ASGI
│   │   settings.py
│   │   urls.py
│   │   wsgi.py
│   │   asgi.py
│
├───authentication/      # Custom User Model, Login/Logout actions
│
├───main/                # Pages (Home, About, Services, Projects, Bookings), Contact & Chatbot REST API
│
├───blog/                # Article models, category listings, comments
│
├───static/              # Global assets (CSS animations, Chatbot scripts, Resumes)
│
└───templates/           # Layout wrappers, headers/footers, custom dashboards
```

---

## 🚀 Setup & Local Installation

### 1. Prerequisite: Install Python
If Python is not recognized in your command terminal, download and run the installer:
- Go to [python.org/downloads](https://www.python.org/downloads/)
- Download **Python 3.10+** (64-bit installer)
- **CRITICAL**: Make sure to check the box **"Add Python.exe to PATH"** before clicking Install.

### 2. Configure Virtual Environment
Open PowerShell or command prompt inside `d:\portfolio` and execute:
```powershell
# Create environment
python -m venv venv

# Activate environment
.\venv\Scripts\activate
```

### 3. Install Dependencies
Ensure you install the required requirements:
```bash
pip install -r requirements.txt
```
*(Note: If you run into issues installing `mysqlclient` without having MySQL tools, you can remove it from `requirements.txt` to run in SQLite-only developer fallback mode. Django will handle it automatically!)*

### 4. Setup Environment File
Create a `.env` file by copying the example template:
```bash
copy .env.example .env
```
Inside `.env`, verify:
- `USE_MYSQL=False` (keep this as `False` to run immediately on zero-setup SQLite. Switch to `True` when you want to connect to MySQL).
- Database credentials (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`).

### 5. Initialize Migrations
Generate database tables by executing:
```bash
python manage.py makemigrations authentication main blog
python manage.py migrate
```

### 6. Create Superuser (Admin Portal Access)
To access the custom stats dashboard and blog portal, create an administrator account:
```bash
python manage.py createsuperuser
```
Provide a username, email, and password.

### 7. Run Server
Launch the development server:
```bash
python manage.py runserver
```
Navigate to [http://127.0.0.1:8000](http://127.0.0.1:8000) inside your web browser.

---

## ⚙️ Administrative Actions & CRUD Operations
- **System Admin Panel**: Access [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) to create/edit projects, services, blog categories, and article drafts.
- **Portfolio Stats Dashboard**: Access [http://127.0.0.1:8000/dashboard/](http://127.0.0.1:8000/dashboard/) after signing in to view incoming contact queries and review calendar bookings.

---

## 🌐 Deploying to Production
For production deployment, configure the following:
1. Update `.env`: Set `DEBUG=False` and supply your actual domain under `ALLOWED_HOSTS`.
2. Connect MySQL: Set `USE_MYSQL=True` and configure your database host credentials.
3. Serve Static Assets: Run `python manage.py collectstatic` to bundle style resources.
4. Deploy using Gunicorn & Nginx proxy:
   ```bash
   gunicorn core.wsgi:application --bind 0.0.0.0:8000
   ```
