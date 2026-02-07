# Ollama AI Platform

A complete, production-ready platform for running AI models locally using Ollama. Features include chat interface, model management, user authentication, and comprehensive monitoring.

## 📋 Features

- 🤖 **AI Chat Interface** - Interactive chat with multiple AI models
- 👥 **User Management** - Authentication, registration, and user profiles
- 🔧 **Model Management** - Download, manage, and switch between AI models
- 💬 **Conversation History** - Save and resume conversations
- 📊 **Monitoring** - Prometheus metrics and Grafana dashboards
- 🔒 **Security** - JWT authentication, rate limiting, CORS protection
- 🚀 **Performance** - Redis caching, response optimization
- 📱 **Responsive UI** - Modern React interface with Tailwind CSS

## 🏗️ Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Frontend  │────▶│   Nginx     │────▶│   Backend   │
│   (React)   │     │   Proxy     │     │  (FastAPI)  │
└─────────────┘     └─────────────┘     └──────┬──────┘
                                               │
                    ┌──────────────────────────┼──────┐
                    │                          │      │
              ┌─────▼─────┐            ┌──────▼──┐  │
              │  Ollama   │            │ Redis   │  │
              │  Server   │            │ Cache   │  │
              └───────────┘            └─────────┘  │
                                                     │
                                              ┌──────▼──────┐
                                              │ PostgreSQL  │
                                              │  Database   │
                                              └─────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- 8GB+ RAM (16GB+ recommended)
- 10GB+ free disk space
- (Optional) NVIDIA GPU with drivers for accelerated inference

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd ollama-ai-platform
```

2. **Create environment file**
```bash
cp .env.example .env
# Edit .env with your configurations
```

3. **Start the platform**
```bash
chmod +x scripts/start.sh
./scripts/start.sh
```

4. **Setup initial models**
```bash
chmod +x scripts/setup-models.sh
./scripts/setup-models.sh
```

5. **Access the application**
- Frontend: http://localhost
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Grafana: http://localhost:3001 (admin/admin)
- Prometheus: http://localhost:9090

## 📦 Project Structure

```
ollama-ai-platform/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── core/           # Core functionality
│   │   ├── models/         # Database & Pydantic models
│   │   ├── services/       # Business logic
│   │   └── main.py         # Application entry point
│   ├── tests/              # Backend tests
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── store/          # State management
│   │   └── App.tsx
│   ├── public/
│   ├── Dockerfile
│   └── package.json
├── nginx/                  # Nginx configuration
│   └── nginx.conf
├── docker/                 # Docker configurations
│   ├── postgres/
│   ├── prometheus/
│   └── grafana/
├── scripts/                # Utility scripts
│   ├── start.sh
│   ├── stop.sh
│   ├── setup-models.sh
│   └── backup.sh
├── docker-compose.yml      # Docker Compose configuration
├── .env.example            # Environment variables template
└── README.md
```

## 🔧 Configuration

### Environment Variables

```env
# Database
POSTGRES_USER=ollama_user
POSTGRES_PASSWORD=your_secure_password
POSTGRES_DB=ollama_db

# Backend
JWT_SECRET=your_jwt_secret_key
ENVIRONMENT=production
OLLAMA_URL=http://ollama:11434

# Redis
REDIS_URL=redis://redis:6379

# Frontend
REACT_APP_API_URL=http://localhost:8000
```

### Available Models

The platform supports all Ollama models. Popular choices:

- **llama3.2** (3B) - Fast, efficient for general use
- **mistral** (7B) - High quality responses
- **codellama** (7B) - Specialized for coding
- **gemma** (2B/7B) - Google's efficient model
- **qwen2.5** (0.5B-72B) - Multilingual support

## 🎯 Usage

### Starting a Chat

1. Register or login to your account
2. Select a model from the dropdown
3. Adjust temperature (0.0 = deterministic, 2.0 = creative)
4. Start chatting!

### Managing Models

Navigate to the Models page to:
- View installed models
- Download new models
- Delete unused models (admin only)

### Conversation History

All conversations are automatically saved and can be:
- Resumed at any time
- Searched and filtered
- Deleted when no longer needed

## 🛠️ Development

### Backend Development

```bash
# Install dependencies
cd backend
pip install -r requirements.txt

# Run locally
uvicorn app.main:app --reload

# Run tests
pytest

# Format code
black app/
flake8 app/
```

### Frontend Development

```bash
# Install dependencies
cd frontend
npm install

# Run locally
npm start

# Build for production
npm run build

# Run tests
npm test
```

## 📊 Monitoring

### Prometheus Metrics

Access metrics at `http://localhost:9090`

Key metrics:
- Request count and latency
- Model usage statistics
- System resource usage
- Cache hit rates

### Grafana Dashboards

Access dashboards at `http://localhost:3001`

Default credentials: `admin` / `admin`

Pre-configured dashboards:
- System Overview
- API Performance
- Model Usage
- User Activity

## 🔒 Security

- JWT-based authentication
- Password hashing with bcrypt
- Rate limiting on all endpoints
- CORS protection
- SQL injection prevention
- XSS protection

## 🚀 Production Deployment

### Using Docker Compose (Recommended)

```bash
# Set environment to production
export ENVIRONMENT=production

# Start services
docker-compose up -d

# View logs
docker-compose logs -f
```

### SSL/TLS Setup

1. Generate SSL certificates
```bash
# Using Let's Encrypt
certbot certonly --standalone -d yourdomain.com
```

2. Update nginx configuration
```nginx
server {
    listen 443 ssl;
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    # ... rest of config
}
```

## 📝 API Documentation

Interactive API documentation available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Key Endpoints

- `POST /api/v1/users/register` - Register new user
- `POST /api/v1/users/login` - Login
- `POST /api/v1/chat/` - Send chat message
- `GET /api/v1/models/` - List models
- `POST /api/v1/models/pull` - Download model
- `GET /api/v1/health/` - Health check

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🆘 Support

- Documentation: Check this README and API docs
- Issues: Report bugs on GitHub Issues
- Community: Join our Discord server

## 🎉 Acknowledgments

- Ollama team for the amazing local AI platform
- FastAPI for the excellent web framework
- React community for frontend tools

---

Made with ❤️ by the Ollama AI Platform team
