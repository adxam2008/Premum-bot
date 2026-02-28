telegram_premium_bot/
├── bot/
│   ├── __init__.py
│   ├── main.py
│   ├── handlers/
│   │   ├── __init__.py
│   │   ├── start.py
│   │   ├── premium.py
│   │   ├── payment.py
│   │   └── admin.py
│   ├── middlewares/
│   │   ├── __init__.py
│   │   ├── rate_limit.py
│   │   ├── auth.py
│   │   └── logging.py
│   ├── keyboards/
│   │   ├── __init__.py
│   │   ├── reply.py
│   │   └── inline.py
│   ├── filters/
│   │   ├── __init__.py
│   │   └── admin.py
│   └── utils/
│       ├── __init__.py
│       └── validators.py
├── core/
│   ├── __init__.py
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py
│   └── logging/
│       ├── __init__.py
│       └── setup.py
├── django_app/
│   ├── __init__.py
│   ├── manage.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── apps/
│   │   ├── users/
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── repository.py
│   │   │   ├── service.py
│   │   │   └── migrations/
│   │   ├── orders/
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── repository.py
│   │   │   ├── service.py
│   │   │   └── migrations/
│   │   ├── payments/
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── repository.py
│   │   │   ├── service.py
│   │   │   └── migrations/
│   │   └── admins/
│   │       ├── __init__.py
│   │       ├── models.py
│   │       ├── repository.py
│   │       └── service.py
│   └── urls.py
├── celery_tasks/
│   ├── __init__.py
│   ├── app.py
│   ├── tasks/
│   │   ├── __init__.py
│   │   ├── notifications.py
│   │   ├── cleanup.py
│   │   └── logging_tasks.py
│   └── beat_schedule.py
├── docker/
│   ├── bot.Dockerfile
│   ├── django.Dockerfile
│   └── celery.Dockerfile
├── scripts/
│   └── entrypoint.sh
├── docker-compose.yml
├── docker-compose.prod.yml
├── .env.example
├── requirements.txt
└── README.md
