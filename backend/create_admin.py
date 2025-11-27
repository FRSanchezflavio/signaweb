"""
Script para crear un usuario administrador de prueba.
"""
from app.db.base import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

def create_admin_user():
    """Crear usuario administrador de prueba"""
    db = SessionLocal()
    
    try:
        # Verificar si ya existe
        existing_user = db.query(User).filter(User.email == "admin@siad.gob.ar").first()
        if existing_user:
            print("⚠️  El usuario admin@siad.gob.ar ya existe")
            return
        
        # Crear usuario
        admin = User(
            email="admin@siad.gob.ar",
            hashed_password=get_password_hash("admin123"),
            full_name="Administrador D-2",
            role="jefe",
            is_active=True
        )
        
        db.add(admin)
        db.commit()
        db.refresh(admin)
        
        print("✅ Usuario administrador creado exitosamente!")
        print(f"   Email: admin@siad.gob.ar")
        print(f"   Password: admin123")
        print(f"   Rol: jefe")
        
    except Exception as e:
        print(f"❌ Error al crear usuario: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_admin_user()
