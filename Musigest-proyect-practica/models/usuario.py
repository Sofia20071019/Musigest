from sqlalchemy import Column, Integer, String #type: ignore
from sqlalchemy.orm import relationship #type: ignore
from config.database import Base

class Usuario(Base):
    __tablename__ = "usuarios" 

    id = Column(Integer, primary_key=True, index=True)
    nombre_usuario = Column(String(50), unique=True, nullable=False)
    contrasena = Column(String(100), nullable=False)
    albums = relationship("Album", back_populates="usuario", cascade="all, delete-orphan")
