from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Security / Development settings
SECRET_KEY = "your-dev-secret-key"   # change in production
DEBUG = True
ALLOWED_HOSTS = ["*"]

# MongoDB Atlas configuration
MONGO_URI = "mongodb+srv://tejasreekokkanti20_db_user:Nekenduku@cluster0.39vwkfw.mongodb.net/insurance_db?retryWrites=true&w=majority"
MONGO_DB_NAME = "insurance_db"
MONGO_PATIENT_COLLECTION = "patients"

# Django installed apps
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "core",
]

# Middleware
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# 🚀 Correct ROOT URL configuration
ROOT_URLCONF = "insurance_project.urls"

# Templates
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "core" / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# WSGI file reference
WSGI_APPLICATION = "insurance_project.wsgi.application"

# Django still needs a default database (SQLite)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Internationalization
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = "static/"

# Default primary key type
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
