import os

import dj_database_url

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REACT_BASE_DIR = os.path.dirname(BASE_DIR)

ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "*").split(",")

DEFAULT_AUTO_FIELD = "django.db.models.AutoField"

# Application definition

INSTALLED_APPS = [
    "tigerpath.apps.TigerPathConfig",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django_cas_ng",
    "django_vite",
    "widget_tweaks",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

AUTHENTICATION_BACKENDS = (
    "django.contrib.auth.backends.ModelBackend",
    "django_cas_ng.backends.CASBackend",
)

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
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

WSGI_APPLICATION = "config.wsgi.application"


# Password validation
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = "en-us"
TIME_ZONE = "America/New_York"
USE_I18N = True
USE_TZ = True


# Set secret key, database
SECRET_KEY = os.getenv("SECRET_KEY", "no7bxov1^uh=ksbp-xyw=#%4pn@01naitpdfj=-3*kao-3w93a")

DATABASES = {}
DATABASES["default"] = dj_database_url.config(
    default="postgres://tigerpath:tigerpath@localhost:5432/tigerpath",
    conn_max_age=60,
)
if DATABASES.get("default"):
    DATABASES["default"]["CONN_HEALTH_CHECKS"] = True
    # SQLite does not accept PostgreSQL connection options like `connect_timeout`.
    if DATABASES["default"].get("ENGINE") != "django.db.backends.sqlite3":
        DATABASES["default"].setdefault("OPTIONS", {})
        DATABASES["default"]["OPTIONS"].setdefault("connect_timeout", 5)


# Read-only token for course data from the TigerJunction engine
JUNCTION_ENGINE_TOKEN = os.getenv("JUNCTION_ENGINE_TOKEN", "").strip()


# Caching
REDIS_URL = os.getenv("REDIS_URL", "").strip()
CACHE_DEFAULT_TIMEOUT = int(os.getenv("CACHE_DEFAULT_TIMEOUT", "300"))
CACHE_MAX_ENTRIES = int(os.getenv("CACHE_MAX_ENTRIES", "2000"))
CACHE_CULL_FREQUENCY = int(os.getenv("CACHE_CULL_FREQUENCY", "3"))
if REDIS_URL:
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.redis.RedisCache",
            "LOCATION": REDIS_URL,
            "TIMEOUT": CACHE_DEFAULT_TIMEOUT,
        }
    }
else:
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
            "LOCATION": "tigerpath-default-cache",
            "TIMEOUT": CACHE_DEFAULT_TIMEOUT,
            "OPTIONS": {
                "MAX_ENTRIES": CACHE_MAX_ENTRIES,
                "CULL_FREQUENCY": CACHE_CULL_FREQUENCY,
            },
        }
    }


# Static files (CSS, JavaScript, Images)

STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")
REACT_STATIC_ROOT = os.path.join(REACT_BASE_DIR, "assets")
STATIC_URL = "/static/"
STATICFILES_DIRS = [
    REACT_STATIC_ROOT,
]

# Ensure STATIC_ROOT exists.
os.makedirs(STATIC_ROOT, exist_ok=True)
os.makedirs(REACT_STATIC_ROOT, exist_ok=True)

# Enable gzip functionality for static files (Django 4.2 STORAGES dict)
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
    },
}


# Django Vite

DJANGO_VITE = {
    "default": {
        "dev_mode": os.getenv("DJANGO_VITE_DEV_MODE", "False").lower() in ("true", "1"),
        "dev_server_host": "localhost",
        "dev_server_port": 3000,
        "static_url_prefix": "dist",
        "manifest_path": os.path.join(REACT_BASE_DIR, "assets", "dist", "manifest.json"),
    }
}


# Security

SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = "DENY"


# CAS Authentication

CAS_SERVER_URL = "https://fed.princeton.edu/cas/"
CAS_FORCE_CHANGE_USERNAME_CASE = "lower"
CAS_LOGIN_MSG = None
CAS_LOGGED_MSG = None
CAS_IGNORE_REFERER = True
CAS_LOGOUT_COMPLETELY = False


# GLOBAL VARIABLES

# ACTIVE_TERMS defines the terms that are scraped by the scraper
# Term numbering system:
#   First digit: always a 1 -- not clear why
#   Second and Third digits: last 2 digits of ending year of schoolyear
#   Fourth digit: the season number, as follows
#     1 = Summer
#     2 = Fall
#     3 = Winter
#     4 = Spring
#   Usually only 2 (Fall) and 4 (Spring) are used.
#
# For example, the Fall 2016 term is 1172 - the ending year is 2017.
# Similarly, the Spring 2017 term is 1174 - the ending year is 2017.
#
# By convention, we keep the 8 most recent semesters in this array.
# Please update this array if you are scraping for new courses.
# ACTIVE_TERMS = MobileApp().get_active_term_codes(n_recent_terms=8)
ACTIVE_TERMS = [1272, 1264, 1262, 1254, 1252, 1244, 1242, 1234, 1232, 1224, 1222, 1214]
