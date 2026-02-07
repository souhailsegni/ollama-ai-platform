#!/bin/bash

echo "🛑 Stopping Ollama AI Platform..."

docker-compose down

echo "✅ All services stopped!"
echo ""
echo "💡 To start again, run: ./scripts/start.sh"
echo "   To remove all data, run: docker-compose down -v"
