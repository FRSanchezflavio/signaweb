# ✅ Base de Datos Configurada - Resumen

## 🎯 Estado Actual

| Componente | Estado | Detalles |
|------------|--------|----------|
| **PostgreSQL** | ✅ Instalado | Versión 16.10 |
| **Base de Datos** | ✅ Creada | `siad_db` |
| **PostGIS** | ⚠️ Pendiente | Funcionalidades geoespaciales deshabilitadas temporalmente |
| **Tablas** | ✅ Creadas | `users`, `crime_reports` |
| **Usuario Admin** | ✅ Creado | admin@siad.gob.ar / admin123 |
| **Backend API** | ✅ Funcionando | http://localhost:8000 |

---

## 📊 Estructura de la Base de Datos

### Tabla: `users`
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR UNIQUE NOT NULL,
    hashed_password VARCHAR NOT NULL,
    full_name VARCHAR,
    role VARCHAR DEFAULT 'analyst',  -- analyst, comisario, jefe
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE
);
```

### Tabla: `crime_reports`
```sql
CREATE TABLE crime_reports (
    id SERIAL PRIMARY KEY,
    tipo VARCHAR,                    -- Tipo de delito
    modalidad VARCHAR,               -- Modalidad delictiva
    descripcion TEXT,
    direccion VARCHAR,
    latitud FLOAT,                   -- Coordenada Y
    longitud FLOAT,                  -- Coordenada X
    fecha_hora TIMESTAMP WITH TIME ZONE,
    franja_horaria VARCHAR,
    arma_utilizada VARCHAR,
    vehiculo_involucrado VARCHAR,
    descripcion_sospechosos TEXT,
    created_by INTEGER REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE,
    texto_original TEXT
);
```

**Nota**: La columna `location` (geometría PostGIS) se agregará cuando instales PostGIS.

---

## 🔐 Credenciales de Acceso

### Usuario Administrador
- **Email**: `admin@siad.gob.ar`
- **Password**: `admin123`
- **Rol**: `jefe` (acceso completo)

### Conexión a la Base de Datos
- **Host**: `localhost`
- **Puerto**: `5432`
- **Base de datos**: `siad_db`
- **Usuario**: `postgres`
- **Contraseña**: `postgres` (o la que configuraste)

---

## ✅ Pruebas Realizadas

### 1. Conexión a PostgreSQL
```bash
✅ psql --version
PostgreSQL 16.10
```

### 2. Creación de Base de Datos
```bash
✅ Base de datos 'siad_db' creada correctamente
```

### 3. Creación de Tablas
```bash
✅ Tablas 'users' y 'crime_reports' creadas
```

### 4. Creación de Usuario Admin
```bash
✅ Usuario admin@siad.gob.ar creado
```

### 5. Login API
```bash
✅ POST /api/v1/auth/login
Respuesta: JWT token generado correctamente
```

---

## 🚀 Próximos Pasos

### 1. Instalar PostGIS (Recomendado)

Para habilitar funcionalidades geoespaciales completas:

**Opción A: Stack Builder**
1. Abrir Stack Builder (incluido con PostgreSQL)
2. Seleccionar PostgreSQL 16
3. Instalar "PostGIS 3.x Bundle"
4. Ejecutar:
   ```bash
   psql -U postgres -d siad_db -c "CREATE EXTENSION postgis;"
   ./venv/Scripts/python.exe init_db.py  # Recrear tablas con PostGIS
   ```

**Opción B: Docker**
```bash
bash setup_docker_db.sh
# Actualizar .env si es necesario
./venv/Scripts/python.exe init_db.py
```

Ver guía completa en: `INSTALL_POSTGIS.md`

### 2. Probar el Sistema

#### Desde el Frontend
1. Abrir: http://localhost:5173
2. Login con: `admin@siad.gob.ar` / `admin123`
3. Navegar a "Carga Inteligente"
4. Probar el procesamiento con IA

#### Desde la API
```bash
# Ver documentación interactiva
http://localhost:8000/docs

# Crear un reporte de prueba
curl -X POST "http://localhost:8000/api/v1/crimes/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "texto_original": "Ayer a las 22hs en calle San Martin 1234 me robaron el celular dos tipos en moto",
    "tipo": "Robo Simple",
    "modalidad": "Motochorro"
  }'
```

### 3. Configurar Google Gemini (Opcional)

Para habilitar el procesamiento con IA:

1. Obtener API Key: https://makersuite.google.com/app/apikey
2. Editar `backend/.env`:
   ```
   GEMINI_API_KEY=tu-api-key-aqui
   ```
3. Reiniciar el servidor backend

---

## 📝 Comandos Útiles

### Ver tablas en la base de datos
```bash
psql -U postgres -d siad_db -c "\dt"
```

### Ver usuarios creados
```bash
psql -U postgres -d siad_db -c "SELECT email, role, is_active FROM users;"
```

### Ver reportes de crímenes
```bash
psql -U postgres -d siad_db -c "SELECT id, tipo, modalidad, direccion FROM crime_reports;"
```

### Backup de la base de datos
```bash
pg_dump -U postgres siad_db > backup_siad_$(date +%Y%m%d).sql
```

### Restore de backup
```bash
psql -U postgres siad_db < backup_siad_20251127.sql
```

---

## ⚠️ Limitaciones Actuales (Sin PostGIS)

Sin PostGIS, las siguientes funcionalidades NO están disponibles:

- ❌ Búsquedas geoespaciales (ej: "delitos a 500m de una escuela")
- ❌ Mapas de calor (heatmaps)
- ❌ Capas QGIS
- ❌ Análisis de proximidad
- ❌ Geometrías complejas (polígonos, líneas)

**Funcionalidades que SÍ funcionan:**
- ✅ Login/Logout
- ✅ Crear reportes con coordenadas lat/long
- ✅ Procesamiento con IA (si configuras Gemini)
- ✅ Dashboard
- ✅ Búsquedas por tipo/modalidad
- ✅ Filtros temporales

---

## 🎉 ¡Todo Listo!

La base de datos está configurada y funcionando. Puedes empezar a usar el sistema inmediatamente.

Para habilitar todas las funcionalidades geoespaciales, instala PostGIS siguiendo la guía en `INSTALL_POSTGIS.md`.
