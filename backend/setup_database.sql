-- Script para configurar la base de datos S.I.A.D.
-- Ejecutar con: psql -U postgres -f setup_database.sql

-- Crear la base de datos si no existe
SELECT 'CREATE DATABASE siad_db'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'siad_db')\gexec

-- Conectar a la base de datos
\c siad_db

-- Habilitar PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;

-- Verificar instalación
SELECT version();
SELECT PostGIS_Version();

-- Mostrar mensaje de éxito
\echo '✅ Base de datos siad_db configurada correctamente'
\echo '✅ PostGIS habilitado'
\echo ''
\echo 'Próximo paso: ejecutar init_db.py para crear las tablas'
