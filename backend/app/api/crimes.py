from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.models.crime import CrimeReport
from app.schemas.crime import CrimeReportCreate, CrimeReportInDB, AIProcessRequest, AIProcessResponse
from app.services.gemini_service import gemini_service
from geoalchemy2.elements import WKTElement

router = APIRouter()


@router.post("/process-ai", response_model=AIProcessResponse)
async def process_with_ai(request: AIProcessRequest):
    """
    Procesa el texto de una denuncia con IA (Gemini) y devuelve información estructurada.
    """
    result = await gemini_service.process_crime_report(request.texto)
    return result


@router.post("/", response_model=CrimeReportInDB)
async def create_crime_report(
    crime_in: CrimeReportCreate,
    db: Session = Depends(get_db)
):
    """
    Crea un nuevo reporte de crimen. El texto_original será procesado por IA.
    """
    # Procesar con IA
    ai_result = await gemini_service.process_crime_report(crime_in.texto_original)
    
    # Crear el reporte con los datos de IA
    crime = CrimeReport(
        tipo=ai_result.get("tipo", crime_in.tipo),
        modalidad=ai_result.get("modalidad", crime_in.modalidad),
        descripcion=crime_in.descripcion,
        direccion=ai_result.get("ubicacion", {}).get("direccion", crime_in.direccion),
        latitud=crime_in.latitud or ai_result.get("ubicacion", {}).get("latitud"),
        longitud=crime_in.longitud or ai_result.get("ubicacion", {}).get("longitud"),
        fecha_hora=crime_in.fecha_hora,
        franja_horaria=crime_in.franja_horaria,
        arma_utilizada=crime_in.arma_utilizada,
        vehiculo_involucrado=crime_in.vehiculo_involucrado,
        descripcion_sospechosos=ai_result.get("involucrados", crime_in.descripcion_sospechosos),
        texto_original=crime_in.texto_original,
        created_by=1  # TODO: Get from authenticated user
    )
    
    # Crear geometría PostGIS si hay coordenadas
    if crime.latitud and crime.longitud:
        crime.location = WKTElement(f'POINT({crime.longitud} {crime.latitud})', srid=4326)
    
    db.add(crime)
    db.commit()
    db.refresh(crime)
    
    return crime


@router.get("/", response_model=List[CrimeReportInDB])
async def get_crime_reports(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Obtiene la lista de reportes de crímenes.
    """
    crimes = db.query(CrimeReport).offset(skip).limit(limit).all()
    return crimes


@router.get("/{crime_id}", response_model=CrimeReportInDB)
async def get_crime_report(crime_id: int, db: Session = Depends(get_db)):
    """
    Obtiene un reporte específico por ID.
    """
    crime = db.query(CrimeReport).filter(CrimeReport.id == crime_id).first()
    if not crime:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    return crime
