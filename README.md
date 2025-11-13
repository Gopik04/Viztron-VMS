# Visitor Management System (VMS)

A production-ready Visitor Management System built with Django (DRF + Channels) backend and React PWA frontend.

## Tech Stack

- **Backend**: Django 4.x, Django REST Framework, Django Channels, Celery, PostgreSQL, Redis
- **Frontend**: React 18, Tailwind CSS, PWA (Service Worker, IndexedDB)
- **Infrastructure**: Docker, Docker Compose, Nginx, Gunicorn

## Quick Start

### Prerequisites

- Docker & Docker Compose
- Node.js 18+ (for local dev)
- Python 3.11+ (for local dev)

### 1. Clone and Setup

```bash
# Clone repository
git clone <repo-url>
cd new_viztron

# Copy environment file
cp .env.example .env

# Edit .env with your settings (database, secrets, etc.)
```

### 2. Start Development Environment

```bash
# Build and start all services
docker-compose up -d --build

# Run migrations
docker-compose exec backend python manage.py migrate

# Create superuser
docker-compose exec backend python manage.py createsuperuser

# Seed sample data
docker-compose exec backend python manage.py loaddata fixtures/seed_data.json

# Collect static files
docker-compose exec backend python manage.py collectstatic --noinput
```

### 3. Access Services

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs/
- **Admin Panel**: http://localhost:8000/admin/

### 4. Run Tests

```bash
# Django tests
docker-compose exec backend pytest

# E2E tests (requires services running)
npm --prefix frontend run test:e2e
```

### 5. Development Commands

```bash
# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild after dependency changes
docker-compose up -d --build --force-recreate
```

## Database Backup & Restore

```bash
# Backup
docker-compose exec db pg_dump -U vms_user vms_db > backup_$(date +%Y%m%d).sql

# Restore
docker-compose exec -T db psql -U vms_user vms_db < backup_20240101.sql
```

## Project Structure

```
new_viztron/
├── backend/                 # Django backend
│   ├── accounts/           # User management
│   ├── visits/             # Visit management
│   ├── devices/            # Device registration
│   ├── deliveries/         # Delivery tracking
│   ├── reports/            # Reporting & exports
│   ├── templates/          # Mail/SMS templates
│   ├── notifications/     # Notifications
│   └── exports/            # Export workers
├── frontend/               # React PWA
│   ├── src/
│   │   ├── pages/         # Page components
│   │   ├── components/    # Reusable components
│   │   ├── services/      # API services
│   │   └── utils/         # Utilities
│   └── public/            # Static assets, manifest
├── docker-compose.yml     # Docker orchestration
├── .github/workflows/     # CI/CD
└── docs/                  # Documentation
```

## Roles & Permissions

- **Admin**: Full system access
- **Host**: Pre-register visitors, approve/reject visits
- **Receptionist/Security**: Check-in/out, approve visits, manage queue
- **Auditor**: Read-only access to reports and audit logs
- **Support**: Device management, troubleshooting

## Features

- ✅ Kiosk mode with QR scanning and photo capture
- ✅ Offline PWA with sync
- ✅ Real-time host approvals via WebSockets
- ✅ Multi-language support
- ✅ Day/Night themes
- ✅ Scheduled exports (CSV/XLSX/PDF)
- ✅ Audit logging
- ✅ Device health monitoring
- ✅ Mail/SMS templates with WYSIWYG editor

## Environment Variables

See `.env.example` for all required variables.

## License

Proprietary

