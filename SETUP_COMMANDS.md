# Setup Commands

## Initial Setup

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd new_viztron
```

### 2. Create Environment File
```bash
cp .env.example .env
# Edit .env with your settings
```

### 3. Start Services
```bash
# Build and start all services
docker-compose up -d --build

# Or use the setup script
chmod +x setup.sh
./setup.sh
```

### 4. Run Migrations
```bash
docker-compose exec backend python manage.py migrate
```

### 5. Create Superuser
```bash
docker-compose exec backend python manage.py createsuperuser
```

### 6. Load Seed Data (Optional)
```bash
docker-compose exec backend python manage.py loaddata fixtures/seed_data.json
```

### 7. Collect Static Files
```bash
docker-compose exec backend python manage.py collectstatic --noinput
```

## Development Commands

### Start Development Environment
```bash
docker-compose up -d
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Stop Services
```bash
docker-compose down
```

### Rebuild After Changes
```bash
docker-compose up -d --build --force-recreate
```

### Access Django Shell
```bash
docker-compose exec backend python manage.py shell
```

### Create New Migration
```bash
docker-compose exec backend python manage.py makemigrations
```

### Run Tests
```bash
# Backend tests
docker-compose exec backend pytest

# Frontend E2E tests (requires services running)
cd frontend
npm install
npm run test:e2e
```

## Database Commands

### Backup Database
```bash
docker-compose exec db pg_dump -U vms_user vms_db > backup_$(date +%Y%m%d_%H%M%S).sql
```

### Restore Database
```bash
docker-compose exec -T db psql -U vms_user vms_db < backup_20240101_120000.sql
```

### Access PostgreSQL
```bash
docker-compose exec db psql -U vms_user vms_db
```

## Frontend Development (Local)

### Install Dependencies
```bash
cd frontend
npm install
```

### Start Dev Server
```bash
npm run dev
```

### Build for Production
```bash
npm run build
```

### Lint Code
```bash
npm run lint
```

## Backend Development (Local)

### Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Run Development Server
```bash
python manage.py runserver
```

### Run Celery Worker
```bash
celery -A config worker --loglevel=info
```

### Run Celery Beat
```bash
celery -A config beat --loglevel=info
```

## Production Deployment

### Build Production Images
```bash
docker-compose -f docker-compose.prod.yml build
```

### Start Production Services
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Run Migrations in Production
```bash
docker-compose -f docker-compose.prod.yml exec backend python manage.py migrate
```

## Quick Reference

### One-Line Start
```bash
docker-compose up -d --build && docker-compose exec backend python manage.py migrate && docker-compose exec backend python manage.py createsuperuser --noinput --username admin --email admin@example.com
```

### Backup Command
```bash
docker-compose exec db pg_dump -U vms_user vms_db | gzip > backup_$(date +%Y%m%d).sql.gz
```

### Restore Command
```bash
gunzip < backup_20240101.sql.gz | docker-compose exec -T db psql -U vms_user vms_db
```

### View Service Status
```bash
docker-compose ps
```

### Restart Service
```bash
docker-compose restart backend
docker-compose restart frontend
```

