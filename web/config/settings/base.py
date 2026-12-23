from pathlib import Path

# web/
BASE_DIR = Path(__file__).resolve().parent.parent.parent
# Layihənin kök qovluğu (ai task/)
PROJECT_ROOT = BASE_DIR.parent

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "apps.fraud",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
            ],
        },
    },
]

# Demo verilənlər bazası istifadə etmir
DATABASES = {}

LANGUAGE_CODE = "az"
TIME_ZONE = "Asia/Baku"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"

FRAUD_MODEL_PATH = PROJECT_ROOT / "models" / "fraud_model.joblib"
FRAUD_SAMPLES_PATH = BASE_DIR / "apps" / "fraud" / "data" / "samples.json"
FRAUD_RANGES_PATH = BASE_DIR / "apps" / "fraud" / "data" / "typical_ranges.json"
