#!/bin/bash

echo "🐳 Configurando PostgreSQL + PostGIS con Docker..."
echo ""

# Verificar si Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "❌ Docker no está instalado."
    echo "Descarga Docker Desktop desde: https://www.docker.com/products/docker-desktop"
    exit 1
fi

# Detener y eliminar contenedor existente si existe
docker stop siad-postgres 2>/dev/null
docker rm siad-postgres 2>/dev/null

# Crear y ejecutar contenedor PostgreSQL + PostGIS
echo "📦 Creando contenedor PostgreSQL + PostGIS..."
docker run --name siad-postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_DB=siad_db \
  -p 5432:5432 \
  -d postgis/postgis:14-3.3

# Esperar a que PostgreSQL esté listo
echo "⏳ Esperando a que PostgreSQL inicie..."
sleep 5

# Verificar que el contenedor está corriendo
if docker ps | grep -q siad-postgres; then
    echo "✅ PostgreSQL + PostGIS está corriendo!"
    echo ""
    echo "📊 Detalles de la base de datos:"
    echo "   Host: localhost"
    echo "   Puerto: 5432"
    echo "   Base de datos: siad_db"
    echo "   Usuario: postgres"
    echo "   Contraseña: postgres"
    echo ""
    echo "🔧 Comandos útiles:"
    echo "   Detener:  docker stop siad-postgres"
    echo "   Iniciar:  docker start siad-postgres"
    echo "   Logs:     docker logs siad-postgres"
    echo "   Eliminar: docker rm -f siad-postgres"
else
    echo "❌ Error al iniciar PostgreSQL"
    docker logs siad-postgres
    exit 1
fi
