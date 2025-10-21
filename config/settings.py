import os
from pathlib import Path

# Base directory do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'coloque-aqui-uma-chave-secreta-segura'

# Ative o modo DEBUG para desenvolvimento
DEBUG = True

# Hosts permitidos para acesso (vazio quando DEBUG=True)
ALLOWED_HOSTS = []

# Aplicativos instalados
INSTALLED_APPS = [
    'widget_tweaks',
    'rest_framework',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'core',  # seu app principal
]

# Middleware padrão
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'  # ajuste conforme seu projeto

# Configuração dos templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # você pode adicionar pastas globais aqui, se quiser
        'APP_DIRS': True,  # essencial para achar templates dentro dos apps
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# WSGI application
WSGI_APPLICATION = 'config.wsgi.application'  # ajuste conforme seu projeto

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'organizador_escolar',
        'USER': 'postgres',  
        'PASSWORD': '123456',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


# Validação de senhas padrão
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internacionalização
LANGUAGE_CODE = 'pt-br'

TIME_ZONE = 'America/Sao_Paulo'

USE_I18N = True

USE_TZ = True

# Arquivos estáticos (CSS, JS, imagens)
STATIC_URL = '/static/'

# Local onde serão coletados arquivos estáticos (em produção)
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Diretórios adicionais para arquivos estáticos (durante desenvolvimento)
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Configuração padrão para auto field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# === Login/Logout ===
LOGIN_URL = "login"             # onde o @login_required redireciona
LOGIN_REDIRECT_URL = "index"    # pra onde vai depois de logar
LOGOUT_REDIRECT_URL = "index"   # pra onde vai depois de sair
