# Guía de Instalación de PostgreSQL + PostGIS

## Opción 1: Docker (Recomendado) 🐳

### Paso 1: Instalar Docker Desktop
1. Descargar desde: https://www.docker.com/products/docker-desktop
2. Instalar y reiniciar el sistema
3. Abrir Docker Desktop y esperar a que inicie

### Paso 2: Ejecutar el script
```bash
cd backend
bash setup_docker_db.sh
```

### Paso 3: Verificar la instalación
```bash
docker ps
# Deberías ver el contenedor "siad-postgres" corriendo
```

---

## Opción 2: Instalación Local en Windows 📦

### Paso 1: Descargar PostgreSQL
1. Ir a: https://www.postgresql.org/download/windows/
2. Descargar el instalador (versión 14 o superior)
3. Ejecutar el instalador

### Paso 2: Durante la instalación
- **Puerto**: 5432 (dejar por defecto)
- **Contraseña**: `postgres` (o la que prefieras)
- **Locale**: Spanish, Argentina
- ✅ Marcar "Stack Builder" al final

### Paso 3: Instalar PostGIS con Stack Builder
1. Stack Builder se abrirá automáticamente
2. Seleccionar tu instalación de PostgreSQL
3. En "Spatial Extensions" → Marcar **PostGIS**
4. Siguiente → Siguiente → Instalar

### Paso 4: Crear la base de datos
Abrir **pgAdmin 4** (instalado con PostgreSQL):

1. Conectar al servidor local
2. Click derecho en "Databases" → "Create" → "Database"
3. Nombre: `siad_db`
4. Owner: `postgres`
5. Save

### Paso 5: Habilitar PostGIS
1. Click derecho en `siad_db` → "Query Tool"
2. Ejecutar:
```sql
CREATE EXTENSION postgis;
SELECT PostGIS_Version();
```

Si ves la versión de PostGIS, ¡está listo! ✅

---

## Opción 3: Línea de Comandos (psql) 💻

### Si ya tienes PostgreSQL instalado:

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

---

## Verificar la Conexión desde Python 🐍

```bash
cd backend
./venv/Scripts/python.exe -c "
from app.db.base import engine
from sqlalchemy import text

try:
    with engine.connect() as conn:
        result = conn.execute(text('SELECT version()'))
        print('✅ Conexión exitosa a PostgreSQL')
        print(result.fetchone()[0])
        
        result = conn.execute(text('SELECT PostGIS_Version()'))
        print('✅ PostGIS está habilitado')
        print('PostGIS version:', result.fetchone()[0])
except Exception as e:
    print('❌ Error de conexión:', e)
"
```

---

## Solución de Problemas 🔧

### Error: "could not connect to server"
- Verificar que PostgreSQL está corriendo:
  - **Docker**: `docker ps` (debe aparecer siad-postgres)
  - **Windows**: Servicios → PostgreSQL
- Verificar el puerto 5432 esté libre
- Revisar credenciales en `backend/.env`

### Error: "database does not exist"
- Crear la base de datos manualmente (ver pasos arriba)

### Error: "extension postgis does not exist"
- Instalar PostGIS (ver Stack Builder o Docker)

### Error: "password authentication failed"
- Verificar contraseña en `backend/.env`
- Asegurarse que coincida con la configuración de PostgreSQL

---

## Comandos Útiles 📝

### Docker
```bash
# Ver logs
docker logs siad-postgres

# Acceder al contenedor
docker exec -it siad-postgres psql -U postgres -d siad_db

# Backup
docker exec siad-postgres pg_dump -U postgres siad_db > backup.sql

# Restore
docker exec -i siad-postgres psql -U postgres siad_db < backup.sql
```

### PostgreSQL Local
```bash
# Backup
pg_dump -U postgres siad_db > backup.sql

# Restore
psql -U postgres siad_db < backup.sql

# Ver bases de datos
psql -U postgres -c "\l"

# Ver tablas
psql -U postgres -d siad_db -c "\dt"
```

---

## Próximo Paso

Una vez que PostgreSQL + PostGIS esté configurado, ejecutar:

```bash
cd backend
./venv/Scripts/python.exe init_db.py
./venv/Scripts/python.exe create_admin.py
```

Esto creará las tablas y el usuario administrador.
