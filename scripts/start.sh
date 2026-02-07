#!/bin/bash

echo "🚀 Starting Ollama AI Platform..."

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p nginx/ssl
mkdir -p docker/postgres
mkdir -p docker/prometheus
mkdir -p docker/grafana/dashboards

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from .env.example..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✅ Created .env file. Please edit it with your configurations."
    else
        echo "❌ .env.example not found. Creating basic .env file..."
        cat > .env << EOF
# Database
POSTGRES_USER=ollama_user
POSTGRES_PASSWORD=change_this_password
POSTGRES_DB=ollama_db

# Backend
JWT_SECRET=change_this_secret_key_to_something_random
ENVIRONMENT=development

# URLs
OLLAMA_URL=http://ollama:11434
REDIS_URL=redis://redis:6379

# Frontend
REACT_APP_API_URL=http://localhost:8000
EOF
    fi
fi

# Pull latest images
echo "📥 Pulling Docker images..."
docker-compose pull

# Start services
echo "🔧 Starting services..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check health
echo "🏥 Checking health..."
if curl -s http://localhost:8000/api/v1/health/ping > /dev/null; then
    echo "✅ Backend is running"
else
    echo "⚠️  Backend might still be starting..."
fi

echo ""
echo "✅ Ollama AI Platform is starting!"
echo ""
echo "📍 Access points:"
echo "   Frontend:    http://localhost"
echo "   Backend API: http://localhost:8000"
echo "   API Docs:    http://localhost:8000/docs"
echo "   Grafana:     http://localhost:3001 (admin/admin)"
echo "   Prometheus:  http://localhost:9090"
echo ""
echo "📝 Next steps:"
echo "   1. Run './scripts/setup-models.sh' to download AI models"
echo "   2. Open http://localhost in your browser"
echo "   3. Register a new account"
echo "   4. Start chatting!"
echo ""
echo "💡 Tips:"
echo "   - View logs: docker-compose logs -f"
echo "   - Stop services: docker-compose down"
echo "   - Restart: docker-compose restart"
echo ""
