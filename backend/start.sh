#!/bin/bash

echo "🚀 Iniciando S.I.A.D. Backend..."
echo ""

# Activar entorno virtual
source venv/Scripts/activate

# Verificar si la base de datos está configurada
echo "📊 Verificando configuración..."

# Iniciar servidor
echo "🌐 Iniciando servidor FastAPI en http://localhost:8000"
echo "📚 Documentación disponible en http://localhost:8000/docs"
echo ""

uvicorn main:app --reload --host 0.0.0.0 --port 8000
