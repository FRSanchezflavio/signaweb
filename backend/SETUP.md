# Backend Setup Guide

## Configuración Inicial

### 1. Instalar PostgreSQL + PostGIS

**Opción A: PostgreSQL Local**
1. Descargar PostgreSQL 14+ desde: https://www.postgresql.org/download/
2. Durante la instalación, incluir Stack Builder
3. Usar Stack Builder para instalar PostGIS

**Opción B: Docker (Recomendado para desarrollo)**
```bash
docker run --name siad-postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=siad_db \
  -p 5432:5432 \
  -d postgis/postgis:14-3.3
```

### 2. Crear la Base de Datos

Si instalaste PostgreSQL localmente:

```bash
# Conectar a PostgreSQL
psql -U postgres

# Crear base de datos
CREATE DATABASE siad_db;

# Conectar a la base de datos
\c siad_db

# Habilitar PostGIS
CREATE EXTENSION postgis;

# Verificar
SELECT PostGIS_Version();

# Salir
\q
```

### 3. Configurar Variables de Entorno

El archivo `.env` ya está creado. Edítalo si necesitas cambiar:
- Credenciales de PostgreSQL
- Puerto de la base de datos
- Google Gemini API Key (opcional)

### 4. Instalar Dependencias

```bash
# Activar entorno virtual
source venv/Scripts/activate  # Git Bash
# O
venv\Scripts\activate  # CMD/PowerShell

# Instalar dependencias
pip install -r requirements.txt
```

### 5. Inicializar Base de Datos

```bash
# Crear tablas
python init_db.py

# Crear usuario administrador de prueba
python create_admin.py
```

### 6. Iniciar Servidor

```bash
# Opción 1: Usando uvicorn directamente
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Opción 2: Usando el script de inicio
bash start.sh
```

El servidor estará disponible en:
- API: http://localhost:8000
- Documentación interactiva: http://localhost:8000/docs
- Redoc: http://localhost:8000/redoc

## Credenciales de Prueba

Después de ejecutar `create_admin.py`:

- **Email**: admin@siad.gob.ar
- **Password**: admin123
- **Rol**: jefe

## Verificar Instalación

### Test 1: Health Check
```bash
curl http://localhost:8000/health
```

Respuesta esperada:
```json
{"status": "healthy"}
```

### Test 2: Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin@siad.gob.ar&password=admin123"
```

### Test 3: Procesar con IA (requiere Gemini API Key)
```bash
curl -X POST http://localhost:8000/api/v1/crimes/process-ai \
  -H "Content-Type: application/json" \
  -d '{"texto": "Ayer a las 22hs en calle San Martin 1234 me robaron el celular dos tipos en moto"}'
```

## Troubleshooting

### Error: "No module named 'app'"
Asegúrate de estar en el directorio `backend/` al ejecutar los comandos.

### Error: "could not connect to server"
Verifica que PostgreSQL esté corriendo:
```bash
# Windows
services.msc  # Buscar PostgreSQL

# Linux/Mac
sudo systemctl status postgresql
```

### Error: "relation does not exist"
Ejecuta `python init_db.py` para crear las tablas.

### Error: "GEMINI_API_KEY not set"
El sistema funcionará sin la API key, pero el procesamiento con IA no estará disponible.
Para obtener una key: https://makersuite.google.com/app/apikey

## Comandos Útiles

```bash
# Ver logs del servidor
uvicorn main:app --reload --log-level debug

# Crear migración con Alembic
alembic revision --autogenerate -m "descripción"

# Aplicar migraciones
alembic upgrade head

# Rollback migración
alembic downgrade -1

# Abrir shell de Python con contexto
python
>>> from app.db.base import SessionLocal
>>> from app.models.user import User
>>> db = SessionLocal()
>>> users = db.query(User).all()
>>> print(users)
```

## Estructura de la Base de Datos

### Tabla: users
- id (PK)
- email (unique)
- hashed_password
- full_name
- role (analyst/comisario/jefe)
- is_active
- created_at
- updated_at

### Tabla: crime_reports
- id (PK)
- tipo (tipo de delito)
- modalidad (modalidad delictiva)
- descripcion
- direccion
- location (PostGIS POINT)
- latitud
- longitud
- fecha_hora
- franja_horaria
- arma_utilizada
- vehiculo_involucrado
- descripcion_sospechosos
- created_by (FK -> users)
- created_at
- updated_at
- texto_original

## Próximos Pasos

1. ✅ Backend configurado
2. ⏳ Configurar PostgreSQL
3. ⏳ Obtener Gemini API Key (opcional)
4. ⏳ Crear tablas (`init_db.py`)
5. ⏳ Crear usuario admin (`create_admin.py`)
6. ⏳ Iniciar servidor
7. ⏳ Probar endpoints desde el frontend
