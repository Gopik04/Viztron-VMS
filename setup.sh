#!/bin/bash
# VMS Setup Script

set -e

echo "🚀 Setting up Visitor Management System..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from .env.example..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your configuration before continuing."
    read -p "Press Enter after editing .env file..."
fi

# Build and start services
echo "🐳 Building and starting Docker containers..."
docker-compose up -d --build

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

# Run migrations
echo "📊 Running database migrations..."
docker-compose exec -T backend python manage.py migrate

# Create superuser
echo "👤 Creating superuser..."
echo "Please enter superuser details:"
docker-compose exec backend python manage.py createsuperuser

# Collect static files
echo "📦 Collecting static files..."
docker-compose exec backend python manage.py collectstatic --noinput

# Load seed data (optional)
read -p "Load sample data? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🌱 Loading sample data..."
    docker-compose exec backend python manage.py loaddata fixtures/seed_data.json || echo "⚠️  Seed data not found, skipping..."
fi

echo "✅ Setup complete!"
echo ""
echo "📋 Services:"
echo "  - Frontend: http://localhost:3000"
echo "  - Backend API: http://localhost:8000"
echo "  - API Docs: http://localhost:8000/api/docs/"
echo "  - Admin Panel: http://localhost:8000/admin/"
echo ""
echo "To stop services: docker-compose down"
echo "To view logs: docker-compose logs -f"

