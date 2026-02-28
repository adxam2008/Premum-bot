# 🤖 Telegram Premium Bot

Enterprise-darajadagi Telegram bot — Premium obuna sotish uchun.

## 🛠 Texnologiyalar

- **Python 3.11+**
- **Aiogram 3.x** — Telegram Bot framework
- **Django 4.2** — Web framework + ORM
- **PostgreSQL 15** — Ma'lumotlar bazasi
- **Redis 7** — Cache + Celery broker + FSM storage
- **Celery** — Background tasklar
- **Docker + docker-compose** — Containerization
- **Structlog** — Structured logging

## 📁 Loyiha Strukturasi

```
telegram_premium_bot/
├── bot/                    # Telegram bot kodi
│   ├── handlers/           # Message/callback handlerlar
│   ├── middlewares/        # Rate limit, logging, auth
│   ├── keyboards/          # Reply va inline keyboardlar
│   ├── filters/            # Admin filter
│   └── utils/              # Validators va helper funksiyalar
├── core/                   # Shared konfiguratsiya va logging
│   ├── config/             # Pydantic settings
│   └── logging/            # Structlog setup
├── django_app/             # Django app
│   ├── apps/
│   │   ├── users/          # User model + repository + service
│   │   ├── orders/         # Order + PriceConfig modellar
│   │   ├── payments/       # PaymentProof modeli
│   │   └── admins/         # Admin model
│   └── settings/           # base / dev / prod settings
├── celery_tasks/           # Celery worker tasklar
├── docker/                 # Dockerfile lar
├── scripts/                # Entrypoint script
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## 🚀 Ishga Tushirish

### 1. Repository klonlash

```bash
git clone <repo_url>
cd telegram_premium_bot
```

### 2. Environment sozlash

```bash
cp .env.example .env
```

`.env` faylini tahrirlang va quyidagi qiymatlarni to'ldiring:

```
BOT_TOKEN=your_real_bot_token
ADMIN_IDS=your_telegram_id
DJANGO_SECRET_KEY=random_secret_key
POSTGRES_PASSWORD=strong_password
PAYMENT_CARD_NUMBER=your_card_number
PAYMENT_CARD_HOLDER=your_name
PAYMENT_BANK_NAME=Uzcard
```

### 3. Docker orqali ishga tushirish

```bash
docker-compose up -d --build
```

### 4. Ma'lumotlar bazasiga dastlabki narxlarni qo'shish

```bash
docker-compose exec django python django_app/manage.py shell -c "
from django_app.apps.orders.models import PriceConfig
PriceConfig.objects.bulk_create([
    PriceConfig(duration_months=1, price=50000),
    PriceConfig(duration_months=3, price=130000),
    PriceConfig(duration_months=6, price=240000),
    PriceConfig(duration_months=12, price=450000),
])
print('Narxlar qo\'shildi!')
"
```

### 5. Django superuser yaratish

```bash
docker-compose exec django python django_app/manage.py createsuperuser
```

## 📊 Xizmatlar

| Xizmat | Port | Tavsif |
|--------|------|--------|
| Django | 8000 | Admin panel va API |
| PostgreSQL | 5432 | Ma'lumotlar bazasi |
| Redis | 6379 | Cache va Celery broker |

## 🔐 Xavfsizlik

- **Rate Limiting**: 60 soniyada 30 ta so'rov
- **Admin Filter**: Faqat ro'yxatdagi admin IDlar ruxsat qilinadi
- **File Validation**: Faqat rasm fayllari, max 10MB
- **Duplicate Protection**: Pending order bo'lsa yangi yaratish bloklanadi
- **SQL Injection**: Django ORM orqali himoyalangan

## 🔄 Celery Tasklar

- `notify_admins_new_order` — Yangi buyurtmada adminlarga xabar
- `cleanup_expired_orders` — Har 6 soatda eski pending orderlarni tozalash

## 📝 Log Fayllar

Loglar `logs/` papkasida saqlandi:
- `logs/app.log` — Bot loglari (JSON format)
- `logs/django.log` — Django loglari

## 🌐 Admin Panel

```
http://localhost:8000/admin/
```

## ⚙️ Production Tavsiyalar

1. `DJANGO_ENV=production` sozlang
2. `DEBUG=False` qiling
3. `DJANGO_SECRET_KEY` ni kuchli random string bilan almashtiring
4. HTTPS sozlang (nginx + certbot)
5. `ALLOWED_HOSTS` ga domeningizni qo'shing
6. Database backuplarini sozlang
7. Redis persistence yoqing
8. Celery worker concurrency sozlang

## 🧪 Testlar

```bash
docker-compose exec bot pytest -v
```

## 📞 Muammo bo'lsa

1. Loglarni tekshiring: `docker-compose logs -f bot`
2. Database ulanishni tekshiring: `docker-compose exec postgres psql -U $POSTGRES_USER -d $POSTGRES_DB`
3. Redis tekshiring: `docker-compose exec redis redis-cli ping`
