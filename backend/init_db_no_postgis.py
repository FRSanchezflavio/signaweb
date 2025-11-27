"""
Script para crear las tablas en la base de datos SIN PostGIS.
Usar solo temporalmente mientras se instala PostGIS.
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, ForeignKey, Boolean
from sqlalchemy.sql import func
from app.db.base import Base, engine
from app.models.user import User

# Modelo temporal de CrimeReport SIN PostGIS
class CrimeReportTemp(Base):
    __tablename__ = "crime_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Información básica
    tipo = Column(String, index=True)
    modalidad = Column(String, index=True)
    descripcion = Column(Text)
    
    # Ubicación (sin geometría PostGIS)
    direccion = Column(String)
    latitud = Column(Float)
    longitud = Column(Float)
    
    # Temporal
    fecha_hora = Column(DateTime(timezone=True))
    franja_horaria = Column(String)
    
    # Recursos utilizados
    arma_utilizada = Column(String)
    vehiculo_involucrado = Column(String)
    
    # Involucrados
    descripcion_sospechosos = Column(Text)
    
    # Metadata
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Texto original procesado por IA
    texto_original = Column(Text)

def init_db():
    """Crear todas las tablas en la base de datos"""
    print("🔧 Creando tablas SIN PostGIS (temporal)...")
    print("⚠️  Nota: Las funcionalidades geoespaciales no estarán disponibles")
    print("")
    
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas creadas exitosamente!")
        print("")
        print("📋 Tablas creadas:")
        print("   - users")
        print("   - crime_reports (sin geometría PostGIS)")
        print("")
        print("🔄 Próximo paso: ejecutar create_admin.py")
    except Exception as e:
        print(f"❌ Error al crear tablas: {e}")
        print("")
        print("💡 Sugerencias:")
        print("   1. Verificar que PostgreSQL esté corriendo")
        print("   2. Verificar credenciales en .env")
        print("   3. Verificar que la base de datos 'siad_db' exista")

if __name__ == "__main__":
    init_db()
