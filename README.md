# Assistant IA local
Chat Streamlit connecté à Ollama avec Docker Compose.

## Lancement
    docker compose up -d --build
    docker compose exec ollama ollama pull llama3.2:1b

Interface : http://localhost:8501

Le prompt système se règle avec la variable SYSTEM_PROMPT dans docker-compose.yml.
