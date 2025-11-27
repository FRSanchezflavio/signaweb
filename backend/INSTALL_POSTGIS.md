# ⚠️ PostGIS No Está Instalado

La base de datos `siad_db` se creó correctamente, pero **PostGIS no está disponible**.

## 🔧 Solución: Instalar PostGIS

### Opción 1: Stack Builder (Recomendado para Windows)

1. **Abrir Stack Builder**
   - Buscar en el menú inicio: "Stack Builder"
   - O ir a: `C:\Program Files\PostgreSQL\16\bin\StackBuilder.exe`

2. **Seleccionar tu instalación de PostgreSQL**
   - Seleccionar "PostgreSQL 16 on port 5432"
   - Click en "Next"

3. **Instalar PostGIS**
   - Expandir "Spatial Extensions"
   - ✅ Marcar **PostGIS 3.x Bundle for PostgreSQL 16**
   - Click en "Next" → "Next" → "Install"

4. **Completar la instalación**
   - Seguir el asistente de instalación
   - Dejar las opciones por defecto
   - Click en "Finish"

5. **Verificar la instalación**
   ```bash
   psql -U postgres -d siad_db -c "CREATE EXTENSION postgis; SELECT PostGIS_Version();"
   ```

---

### Opción 2: Descarga Manual

1. **Descargar PostGIS**
   - Ir a: https://postgis.net/windows_downloads/
   - Descargar el instalador para PostgreSQL 16

2. **Ejecutar el instalador**
   - Seguir las instrucciones
   - Seleccionar la instalación de PostgreSQL 16

3. **Habilitar en la base de datos**
   ```bash
   psql -U postgres -d siad_db -c "CREATE EXTENSION postgis;"
   ```

---

### Opción 3: Usar Docker (Alternativa)

Si prefieres no instalar PostGIS localmente, puedes usar Docker:

1. **Instalar Docker Desktop**
   - Descargar: https://www.docker.com/products/docker-desktop
   - Instalar y reiniciar

2. **Ejecutar el script**
   ```bash
   bash setup_docker_db.sh
   ```

3. **Actualizar `.env`**
   - No es necesario cambiar nada, ya está configurado para `localhost:5432`

---

## ✅ Después de Instalar PostGIS

Una vez instalado PostGIS, ejecutar:

```bash
# 1. Habilitar PostGIS en la base de datos
psql -U postgres -d siad_db -c "CREATE EXTENSION postgis;"

# 2. Verificar
psql -U postgres -d siad_db -c "SELECT PostGIS_Version();"

# 3. Crear las tablas
./venv/Scripts/python.exe init_db.py

# 4. Crear usuario administrador
./venv/Scripts/python.exe create_admin.py
```

---

## 🚀 Alternativa: Continuar sin PostGIS (Temporal)

Si quieres probar el sistema sin funcionalidades geoespaciales por ahora:

1. **Modificar los modelos** (temporal)
   - Comentar las líneas que usan `Geometry` en `app/models/crime.py`

2. **Crear las tablas**
   ```bash
   ./venv/Scripts/python.exe init_db.py
   ```

3. **Crear usuario admin**
   ```bash
   ./venv/Scripts/python.exe create_admin.py
   ```

**Nota**: Sin PostGIS, no podrás usar:
- Mapas geoespaciales
- Búsquedas por proximidad
- Heatmaps
- Capas QGIS

---

## 📞 ¿Necesitas Ayuda?

Si tienes problemas instalando PostGIS, avísame y te ayudo con:
- Configuración de Docker
- Instalación manual paso a paso
- Modificación temporal del código para trabajar sin PostGIS
