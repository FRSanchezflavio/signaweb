"""
Script para crear las tablas en la base de datos.
Ejecutar después de configurar PostgreSQL.
"""
from app.db.base import Base, engine
from app.models.user import User
from app.models.crime import CrimeReport

def init_db():
    """Crear todas las tablas en la base de datos"""
    print("Creando tablas en la base de datos...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tablas creadas exitosamente!")

if __name__ == "__main__":
    init_db()
