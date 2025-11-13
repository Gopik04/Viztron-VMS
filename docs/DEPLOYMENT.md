# Deployment Guide

## Production Deployment

### Prerequisites

- Docker & Docker Compose
- Domain name with DNS configured
- SSL certificate (Let's Encrypt recommended)

### Environment Variables

Create a `.env` file with production values:

```bash
SECRET_KEY=<generate-strong-secret>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database (use managed PostgreSQL in production)
DB_NAME=vms_prod
DB_USER=vms_user
DB_PASSWORD=<strong-password>
DB_HOST=db
DB_PORT=5432

# Redis
REDIS_URL=redis://redis:6379/0

# Email
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.sendgrid.net
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=apikey
EMAIL_HOST_PASSWORD=<sendgrid-api-key>
DEFAULT_FROM_EMAIL=noreply@yourdomain.com

# Security
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
PII_ENCRYPTION_KEY=<32-byte-key>

# Sentry
SENTRY_DSN=<sentry-dsn>
SENTRY_ENVIRONMENT=production
```

### SSL/TLS Setup (Let's Encrypt)

1. Install Certbot:
```bash
sudo apt-get update
sudo apt-get install certbot python3-certbot-nginx
```

2. Obtain certificate:
```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

3. Auto-renewal is set up automatically by certbot.

### Gunicorn Configuration

Create `backend/gunicorn_config.py`:

```python
bind = "0.0.0.0:8000"
workers = 4
worker_class = "sync"
timeout = 120
keepalive = 5
max_requests = 1000
max_requests_jitter = 50
```

### Nginx Configuration

Update `nginx/nginx.conf` for production with SSL:

```nginx
server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # SSL configuration
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # ... rest of configuration
}

server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}
```

### Database Backup

Set up automated backups:

```bash
# Backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
docker-compose exec -T db pg_dump -U vms_user vms_db > backup_$DATE.sql
# Upload to S3 or backup storage
aws s3 cp backup_$DATE.sql s3://your-backup-bucket/
```

### Monitoring

1. **Sentry**: Error tracking (configured in settings)
2. **Prometheus/Grafana**: Set up metrics collection
3. **Log aggregation**: Use ELK stack or CloudWatch

### Scaling

For high traffic:

1. Use managed PostgreSQL (RDS, Cloud SQL)
2. Use managed Redis (ElastiCache, Cloud Memorystore)
3. Scale workers: `docker-compose scale celery=4`
4. Use load balancer for multiple backend instances
5. CDN for static files (CloudFront, Cloudflare)

### Health Checks

- Backend: `GET /health/`
- Frontend: Check if serving HTML
- Database: `pg_isready`
- Redis: `redis-cli ping`

### Updates

```bash
# Pull latest code
git pull origin main

# Rebuild and restart
docker-compose down
docker-compose up -d --build

# Run migrations
docker-compose exec backend python manage.py migrate

# Collect static files
docker-compose exec backend python manage.py collectstatic --noinput
```

