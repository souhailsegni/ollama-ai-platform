# 🚀 Ollama AI Platform - Quick Start Guide

Get up and running with the Ollama AI Platform in 5 minutes!

## Prerequisites Checklist

- [ ] Docker installed and running
- [ ] Docker Compose installed
- [ ] 8GB+ RAM available
- [ ] 10GB+ free disk space
- [ ] (Optional) NVIDIA GPU for faster inference

## Step 1: Get the Code

```bash
# If you have the code already
cd ollama-ai-platform

# Or clone from repository
git clone <your-repo-url>
cd ollama-ai-platform
```

## Step 2: Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# IMPORTANT: Edit .env and change these values:
# - POSTGRES_PASSWORD
# - JWT_SECRET

# Quick way to generate a secure JWT secret:
openssl rand -base64 32
```

## Step 3: Start the Platform

```bash
# Make scripts executable
chmod +x scripts/*.sh

# Start all services
./scripts/start.sh
```

This will:
- Pull Docker images
- Start all containers (Ollama, Backend, Frontend, Database, Cache)
- Initialize the database
- Set up monitoring

**Wait 30-60 seconds** for all services to be ready.

## Step 4: Download AI Models

```bash
# Run the model setup script
./scripts/setup-models.sh

# Choose option 1 to download llama3.2 (recommended for beginners)
# Or option 7 to download all popular models
```

Model download times:
- llama3.2 (3B): ~2-3 minutes
- mistral (7B): ~5-7 minutes
- All models: ~15-20 minutes

## Step 5: Access the Platform

Open your browser and go to:

**http://localhost**

You should see the login/register page.

## Step 6: Create Your Account

1. Click "Register here"
2. Fill in:
   - Email
   - Username
   - Password (min 8 characters)
3. Click "Register"
4. You'll be automatically logged in!

## Step 7: Start Chatting!

1. You're now on the Chat page
2. Select a model from the dropdown (llama3.2 is good to start)
3. Type a message like "Hello! Tell me about yourself."
4. Press Enter or click Send
5. Watch the AI respond!

## 🎉 Congratulations!

You're now running AI models locally on your own hardware!

## Next Steps

### Try Different Models
- Click "Models" in the sidebar to see all available models
- Try Code Llama for programming questions
- Try Mistral for more detailed responses

### Adjust Settings
- **Temperature**: 0.0 = predictable, 2.0 = creative
- **Model**: Different models have different strengths

### Save Conversations
- All your chats are automatically saved
- Click "Conversations" to see history
- Resume any previous conversation

## Common Issues & Solutions

### Services won't start
```bash
# Check if Docker is running
docker ps

# If not, start Docker Desktop or Docker daemon

# Reset everything
docker-compose down -v
./scripts/start.sh
```

### Can't download models
```bash
# Check Ollama is running
docker ps | grep ollama

# If not running, restart services
docker-compose restart ollama

# Try manual download
docker exec ollama-server ollama pull llama3.2
```

### Frontend shows "Connection Error"
```bash
# Check backend is running
curl http://localhost:8000/api/v1/health/ping

# If not working, check logs
docker-compose logs backend

# Restart backend
docker-compose restart backend
```

### Forgot to change .env passwords
```bash
# Stop services
docker-compose down -v

# Edit .env file
nano .env

# Start again
./scripts/start.sh
```

## Useful Commands

```bash
# View all logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f ollama

# Restart a service
docker-compose restart backend

# Stop everything
./scripts/stop.sh

# Remove all data and start fresh
docker-compose down -v
./scripts/start.sh

# Check what models are downloaded
docker exec ollama-server ollama list

# Download a specific model
docker exec ollama-server ollama pull <model-name>
```

## Access Other Services

- **API Documentation**: http://localhost:8000/docs
- **Grafana Dashboards**: http://localhost:3001 (admin/admin)
- **Prometheus Metrics**: http://localhost:9090
- **Health Check**: http://localhost:8000/api/v1/health/

## Performance Tips

### For Faster Responses:
1. Use smaller models (2B-7B parameters)
2. If you have a GPU, make sure it's being used
3. Lower the temperature setting
4. Keep conversations focused

### To Check GPU Usage:
```bash
# If you have NVIDIA GPU
nvidia-smi

# Check if Ollama is using GPU
docker exec ollama-server nvidia-smi
```

## Getting Help

1. Check this QUICKSTART guide
2. Read the full README.md
3. Check PROJECT_STRUCTURE.md for architecture details
4. View logs: `docker-compose logs -f`
5. Check API docs: http://localhost:8000/docs

## What to Try Next

### Experiment with Prompts:
- "Write a Python function to calculate fibonacci numbers"
- "Explain quantum computing like I'm 5"
- "Create a haiku about programming"
- "Help me debug this code: [paste code]"

### Try Different Use Cases:
- Code assistance
- Writing help
- Research and summarization
- Learning new topics
- Creative writing

### Customize Your Setup:
- Edit temperature and other parameters
- Try different models for different tasks
- Organize conversations by project
- Share interesting responses

## Resource Usage

Expected resource consumption:
- **RAM**: 4-8GB (depending on model)
- **Disk**: 2-10GB per model
- **CPU**: 50-100% during inference
- **GPU**: 50-100% if available

## Security Notes

- Default setup is for local use only
- Change default passwords in .env
- For internet access, set up SSL/TLS
- Keep JWT_SECRET secure
- Regular backups recommended

## Pro Tips

1. **Keyboard Shortcuts**:
   - Enter: Send message
   - Shift+Enter: New line in message

2. **Model Selection**:
   - Small tasks: gemma (2B)
   - General use: llama3.2 (3B)
   - Complex tasks: mistral (7B)
   - Coding: codellama (7B)

3. **Temperature Guide**:
   - 0.0-0.3: Factual, consistent
   - 0.4-0.7: Balanced
   - 0.8-2.0: Creative, varied

4. **Caching**:
   - Similar questions get cached responses
   - Faster response times
   - Automatically managed

---

**You're all set! Enjoy your private AI platform! 🎉**

Need more help? Check the full documentation or create an issue on GitHub.
