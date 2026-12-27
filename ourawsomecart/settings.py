import os
from pathlib import Path
import cloudinary
import cloudinary.uploader
import cloudinary.api
from decouple import config

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# 1. SECURITY CONFIGURATION
SECRET_KEY = config('SECRET_KEY', default='django-insecure-fallback-key-for-local-dev')

DEBUG = config('DEBUG', default=True, cast=bool)
if config('RENDER', default=False, cast=bool) or os.environ.get('RENDER'):
    DEBUG = False

ALLOWED_HOSTS = ['localhost', '127.0.0.1']
RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

# 2. CLOUDINARY CONFIGURATION
cloudinary.config(
    cloud_name=config('CLOUDINARY_CLOUD_NAME'),
    api_key=config('CLOUDINARY_API_KEY'),
    api_secret=config('CLOUDINARY_API_SECRET'),
    secure=True
)

CLOUDINARY_STORAGE = {
    'CLOUD_NAME': config('CLOUDINARY_CLOUD_NAME'),
    'API_KEY': config('CLOUDINARY_API_KEY'),
    'API_SECRET': config('CLOUDINARY_API_SECRET'),
}

# 3. APPLICATION DEFINITION
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',  # LOAD CORE STATICFILES FIRST

    'cloudinary_storage',           # Third-party storage tags load next
    'cloudinary',

    'shop.apps.ShopConfig',
    'blog',
]


MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Intercepts static assets early
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ourawsomecart.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'ourawsomecart.wsgi.application'

import dj_database_url
import os

DATABASES = {
    'default': dj_database_url.config(
        default=f"sqlite:///{os.path.join(BASE_DIR, 'db.sqlite3')}",
        conn_max_age=600
    )
}


# 5. PASSWORD VALIDATION
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# 6. INTERNATIONALIZATION & LOCALIZATION
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Karachi'
USE_I18N = True
USE_TZ = True

# 7. STATIC & MEDIA FILES CONFIGURATION (Unified for Django 5.x)
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

if DEBUG:
    # Local Development Storage Layout
    STORAGES = {
        "default": {
            "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    }
else:
    # Render Production Storage Layout
    STORAGES = {
        "default": {
            "BACKEND": "cloudinary_storage.storage.MediaCloudinaryStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.StaticFilesStorage",
        },
    }

    # THE DUO PATCH: Explicitly add legacy settings to stop django-cloudinary-storage from throwing 500 crashes
    STATICFILES_STORAGE = 'whitenoise.storage.StaticFilesStorage'
    DEFAULT_FILE_STORAGE = 'cloudinary_storage.storage.MediaCloudinaryStorage'  # CRITICAL ADDITION
# 8. JAZZCASH PAYMENT GATEWAY (Demo-Safe Relative URLs)
JAZZCASH_MERCHANT_ID = config('JAZZCASH_MERCHANT_ID', default='DEMO_MERCHANT')
JAZZCASH_PASSWORD = config('JAZZCASH_PASSWORD', default='DEMO_PASS')
JAZZCASH_INTEGRITY_SALT = config('JAZZCASH_INTEGRITY_SALT', default='DEMO_SALT_KEY')

JAZZCASH_URL = config('JAZZCASH_URL', default='/shop/mock-jazzcash-gateway/')
JAZZCASH_RETURN_URL = config('JAZZCASH_RETURN_URL', default='/shop/jazzcash-response/')

# 9. EASYPAISA SANDBOX / DEMO CREDENTIALS
EASYPAISA_STORE_ID = config('EASYPAISA_STORE_ID', default='DEMO_STORE')
EASYPAISA_USERNAME = config('EASYPAISA_USERNAME', default='')
EASYPAISA_PASSWORD = config('EASYPAISA_PASSWORD', default='')
EASYPAISA_HASH_KEY = config('EASYPAISA_HASH_KEY', default='DEMO123456789012')

EASYPAISA_PAYMENT_URL = config('EASYPAISA_PAYMENT_URL', default='/shop/mock-jazzcash-gateway/')
EASYPAISA_POST_BACK_URL = config('EASYPAISA_POST_BACK_URL', default='/shop/easypaisa-response/')

# 10. EMAIL CONFIGURATION
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
