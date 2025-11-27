from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CrimeReportBase(BaseModel):
    tipo: Optional[str] = None
    modalidad: Optional[str] = None
    descripcion: Optional[str] = None
    direccion: Optional[str] = None
    latitud: Optional[float] = None
    longitud: Optional[float] = None
    fecha_hora: Optional[datetime] = None
    franja_horaria: Optional[str] = None
    arma_utilizada: Optional[str] = None
    vehiculo_involucrado: Optional[str] = None
    descripcion_sospechosos: Optional[str] = None


class CrimeReportCreate(CrimeReportBase):
    texto_original: str  # Texto que será procesado por IA


class CrimeReportUpdate(CrimeReportBase):
    pass


class CrimeReportInDB(CrimeReportBase):
    id: int
    created_by: int
    created_at: datetime
    texto_original: str
    
    class Config:
        from_attributes = True


class AIProcessRequest(BaseModel):
    texto: str


class AIProcessResponse(BaseModel):
    tipo: str
    modalidad: str
    ubicacion: dict
    involucrados: str
    confianza: float
