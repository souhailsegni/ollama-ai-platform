# Ollama AI Platform - Project Structure

## 📁 Complete File Structure

```
ollama-ai-platform/
│
├── 📄 README.md                          # Main documentation
├── 📄 .gitignore                         # Git ignore rules
├── 📄 .env.example                       # Environment variables template
├── 📄 docker-compose.yml                 # Docker orchestration
│
├── 📂 backend/                           # Python FastAPI Backend
│   ├── 📄 Dockerfile                     # Backend container definition
│   ├── 📄 requirements.txt               # Python dependencies
│   ├── 📂 app/
│   │   ├── 📄 main.py                    # Application entry point
│   │   ├── 📂 api/                       # API endpoints
│   │   │   ├── 📄 chat.py               # Chat endpoints
│   │   │   ├── 📄 models.py             # Model management endpoints
│   │   │   ├── 📄 users.py              # User authentication endpoints
│   │   │   ├── 📄 admin.py              # Admin endpoints
│   │   │   └── 📄 health.py             # Health check endpoints
│   │   ├── 📂 core/                      # Core functionality
│   │   │   ├── 📄 config.py             # Application configuration
│   │   │   ├── 📄 database.py           # Database setup
│   │   │   ├── 📄 redis_client.py       # Redis cache client
│   │   │   └── 📄 security.py           # Auth & security utils
│   │   ├── 📂 models/                    # Data models
│   │   │   ├── 📄 database.py           # SQLAlchemy models
│   │   │   └── 📄 schemas.py            # Pydantic schemas
│   │   ├── 📂 services/                  # Business logic
│   │   │   └── 📄 ollama_service.py     # Ollama integration
│   │   └── 📂 utils/                     # Utility functions
│   └── 📂 tests/                         # Backend tests
│
├── 📂 frontend/                          # React TypeScript Frontend
│   ├── 📄 Dockerfile                     # Frontend container definition
│   ├── 📄 package.json                   # Node dependencies
│   ├── 📄 tsconfig.json                  # TypeScript config
│   ├── 📂 public/                        # Static assets
│   │   ├── 📄 index.html
│   │   └── 📄 favicon.ico
│   └── 📂 src/
│       ├── 📄 App.tsx                    # Main React component
│       ├── 📄 App.css                    # Styles
│       ├── 📄 index.tsx                  # React entry point
│       ├── 📂 components/                # Reusable components
│       │   ├── 📄 Layout.tsx            # Main layout wrapper
│       │   ├── 📄 Navbar.tsx            # Navigation bar
│       │   ├── 📄 Sidebar.tsx           # Side navigation
│       │   └── 📄 MessageBubble.tsx     # Chat message component
│       ├── 📂 pages/                     # Page components
│       │   ├── 📄 Login.tsx             # Login page
│       │   ├── 📄 Register.tsx          # Registration page
│       │   ├── 📄 Chat.tsx              # Main chat interface
│       │   ├── 📄 Conversations.tsx     # Conversation history
│       │   ├── 📄 Models.tsx            # Model management
│       │   └── 📄 Settings.tsx          # User settings
│       ├── 📂 services/                  # API services
│       │   └── 📄 api.ts                # API client
│       ├── 📂 store/                     # State management
│       │   ├── 📄 authStore.ts          # Auth state (Zustand)
│       │   └── 📄 chatStore.ts          # Chat state
│       ├── 📂 hooks/                     # Custom React hooks
│       │   ├── 📄 useChat.ts
│       │   └── 📄 useModels.ts
│       ├── 📂 types/                     # TypeScript types
│       │   └── 📄 index.ts
│       └── 📂 utils/                     # Utility functions
│           └── 📄 formatters.ts
│
├── 📂 nginx/                             # Nginx Reverse Proxy
│   ├── 📄 nginx.conf                     # Nginx configuration
│   └── 📂 ssl/                           # SSL certificates (git-ignored)
│
├── 📂 docker/                            # Docker configurations
│   ├── 📂 postgres/
│   │   └── 📄 init.sql                  # Database initialization
│   ├── 📂 prometheus/
│   │   └── 📄 prometheus.yml            # Prometheus config
│   └── 📂 grafana/
│       └── 📂 dashboards/               # Grafana dashboards
│
├── 📂 scripts/                           # Utility scripts
│   ├── 📄 start.sh                       # Start the platform
│   ├── 📄 stop.sh                        # Stop the platform
│   ├── 📄 setup-models.sh                # Download AI models
│   ├── 📄 backup.sh                      # Backup database
│   └── 📄 logs.sh                        # View logs
│
└── 📂 docs/                              # Additional documentation
    ├── 📄 API.md                         # API documentation
    ├── 📄 DEPLOYMENT.md                  # Deployment guide
    └── 📄 DEVELOPMENT.md                 # Development guide
```

## 🎯 Key Components

### Backend Architecture
```
┌─────────────────────────────────────────┐
│         FastAPI Application             │
├─────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────┐ │
│  │   API   │  │ Service │  │  Core   │ │
│  │ Routes  │─▶│  Layer  │─▶│  Utils  │ │
│  └─────────┘  └─────────┘  └─────────┘ │
│       │            │             │      │
│  ┌────▼────────────▼─────────────▼───┐ │
│  │      Database & Cache Layer       │ │
│  │  (PostgreSQL, Redis, Ollama)      │ │
│  └────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

### Frontend Architecture
```
┌─────────────────────────────────────────┐
│         React Application               │
├─────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────┐ │
│  │  Pages  │  │Component│  │  Store  │ │
│  │         │─▶│   Tree  │◀─│ (State) │ │
│  └─────────┘  └─────────┘  └─────────┘ │
│       │            │             │      │
│  ┌────▼────────────▼─────────────▼───┐ │
│  │         API Service Layer         │ │
│  │      (Axios + TypeScript)         │ │
│  └────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

## 🔄 Data Flow

1. **User Request** → Frontend (React)
2. **Frontend** → API Service (Axios)
3. **API Service** → Nginx (Reverse Proxy)
4. **Nginx** → Backend (FastAPI)
5. **Backend** → Ollama Service / Database / Redis
6. **Response** ← Reverse path

## 🚀 Quick Commands

```bash
# Start everything
./scripts/start.sh

# Setup models
./scripts/setup-models.sh

# View logs
docker-compose logs -f

# Stop everything
./scripts/stop.sh

# Rebuild specific service
docker-compose up -d --build backend

# Access database
docker exec -it ollama-postgres psql -U ollama_user -d ollama_db

# Access Ollama CLI
docker exec -it ollama-server ollama list
```

## 📊 Monitoring Endpoints

- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3001
- **Backend Metrics**: http://localhost:8000/metrics
- **Health Check**: http://localhost:8000/api/v1/health/

## 🔐 Default Credentials

**Grafana:**
- Username: `admin`
- Password: `admin` (change on first login)

**First User:**
- Register through the UI at http://localhost/register

## 📦 Docker Volumes

- `ollama-data`: Ollama models storage
- `postgres-data`: PostgreSQL database
- `redis-data`: Redis cache
- `prometheus-data`: Prometheus metrics
- `grafana-data`: Grafana dashboards

## 🎓 Learning Resources

- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- Ollama: https://ollama.ai/
- Docker: https://docs.docker.com/
- PostgreSQL: https://www.postgresql.org/docs/

## 💡 Tips

1. **Development Mode**: Frontend and backend auto-reload on code changes
2. **Production Mode**: Set `ENVIRONMENT=production` in .env
3. **GPU Usage**: Requires NVIDIA GPU and drivers
4. **Model Selection**: Start with smaller models (2B-7B) for testing
5. **Disk Space**: Reserve at least 20GB for models

## 🆘 Troubleshooting

**Services won't start:**
```bash
docker-compose down -v  # Remove all volumes
docker-compose up -d    # Start fresh
```

**Ollama can't find models:**
```bash
docker exec ollama-server ollama list
docker exec ollama-server ollama pull llama3.2
```

**Database connection issues:**
```bash
docker-compose restart postgres
docker-compose logs postgres
```

**Frontend can't reach backend:**
- Check REACT_APP_API_URL in .env
- Verify nginx is running: `docker ps | grep nginx`
