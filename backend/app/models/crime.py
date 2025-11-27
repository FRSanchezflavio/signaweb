from sqlalchemy import Column, Integer, String, Text, DateTime, Float, ForeignKey
from sqlalchemy.sql import func
from geoalchemy2 import Geometry
from app.db.base import Base


class CrimeReport(Base):
    __tablename__ = "crime_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Información básica
    tipo = Column(String, index=True)  # Robo Agravado, Hurto, etc.
    modalidad = Column(String, index=True)  # Mechera, Motochorro, Escruche, etc.
    descripcion = Column(Text)
    
    # Ubicación
    direccion = Column(String)
    location = Column(Geometry('POINT', srid=4326))  # PostGIS geometry
    latitud = Column(Float)
    longitud = Column(Float)
    
    # Temporal
    fecha_hora = Column(DateTime(timezone=True))
    franja_horaria = Column(String)  # Madrugada, Mañana, Tarde, Noche
    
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
