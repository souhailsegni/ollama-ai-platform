#!/bin/bash

echo "🤖 Setting up AI Models for Ollama..."

# Check if ollama container is running
if ! docker ps | grep -q ollama-server; then
    echo "❌ Ollama server is not running. Please start it first with './scripts/start.sh'"
    exit 1
fi

echo ""
echo "Available models to download:"
echo "1. llama3.2 (3B) - Fast, efficient, recommended for most users"
echo "2. mistral (7B) - High quality, balanced performance"
echo "3. codellama (7B) - Specialized for coding tasks"
echo "4. gemma (2B) - Lightweight, very fast"
echo "5. qwen2.5 (7B) - Multilingual support"
echo "6. Custom - Enter your own model name"
echo "7. All of the above (requires ~20GB+ disk space)"
echo ""

read -p "Select models to download (e.g., 1,2,3 or 7 for all): " selection

download_model() {
    local model_name=$1
    echo ""
    echo "📥 Downloading $model_name..."
    docker exec ollama-server ollama pull $model_name
    if [ $? -eq 0 ]; then
        echo "✅ $model_name downloaded successfully"
    else
        echo "❌ Failed to download $model_name"
    fi
}

# Process selection
IFS=',' read -ra MODELS <<< "$selection"
for choice in "${MODELS[@]}"; do
    case $choice in
        1)
            download_model "llama3.2"
            ;;
        2)
            download_model "mistral"
            ;;
        3)
            download_model "codellama"
            ;;
        4)
            download_model "gemma"
            ;;
        5)
            download_model "qwen2.5"
            ;;
        6)
            read -p "Enter model name: " custom_model
            download_model "$custom_model"
            ;;
        7)
            download_model "llama3.2"
            download_model "mistral"
            download_model "codellama"
            download_model "gemma"
            download_model "qwen2.5"
            ;;
        *)
            echo "⚠️  Invalid selection: $choice"
            ;;
    esac
done

echo ""
echo "📋 Currently available models:"
docker exec ollama-server ollama list

echo ""
echo "✅ Model setup complete!"
echo ""
echo "💡 You can now start using these models in the chat interface."
echo "   To add more models later, run: docker exec ollama-server ollama pull <model-name>"
echo ""
