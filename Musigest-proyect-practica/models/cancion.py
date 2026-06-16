from sqlalchemy import Column, Integer, String, ForeignKey #type: ignore
from sqlalchemy.orm import relationship #type: ignore
from config.database import Base

class Cancion(Base):
    __tablename__ = "canciones"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    minutos = Column(Integer, nullable=False)
    segundos = Column(Integer, nullable=False)
    interprete = Column(String(100), nullable=False)
    album_id = Column(Integer, ForeignKey("albums.id", ondelete="CASCADE"))

    # Relación
    album = relationship("Album", back_populates="canciones")