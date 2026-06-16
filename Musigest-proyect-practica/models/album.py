from sqlalchemy import Column, Integer, String, ForeignKey, Enum #type: ignore
from sqlalchemy.orm import relationship #type: ignore
import enum
from config.database import Base

class MedioEnum(enum.Enum):
    DISCO = "DISCO"
    CASETE = "CASETE"
    CD = "CD"

class Album(Base):
    __tablename__ = "albums"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    año = Column(Integer, nullable=False)
    descripcion = Column(String(255), nullable=True)
    medio = Column(Enum(MedioEnum), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"))

    # Relaciones
    usuario = relationship("Usuario", back_populates="albums")
    canciones = relationship("Cancion", back_populates="album", cascade="all, delete-orphan")