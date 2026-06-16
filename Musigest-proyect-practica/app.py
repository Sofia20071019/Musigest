from config.database import engine, Base, SessionLocal
from models.usuario import Usuario
from models.album import Album, MedioEnum
from models.cancion import Cancion

print("Creando tablas en MySQL Workbench...")
Base.metadata.create_all(bind=engine)
print("¡Tablas creadas con éxito!")

db = SessionLocal()

try:
    username_test = "lorenzo_melomano"
    
    # Verificar si el usuario ya existe antes de registrar [cite: 54]
    usuario_existente = db.query(Usuario).filter(Usuario.nombre_usuario == username_test).first()
    
    if not usuario_existente:
        nuevo_usuario = Usuario(nombre_usuario=username_test, contrasena="password123")
        db.add(nuevo_usuario)
        db.commit()
        db.refresh(nuevo_usuario)
        print(f"Usuario '{nuevo_usuario.nombre_usuario}' registrado con éxito.")
    else:
        print(f"Error: El nombre de usuario '{username_test}' ya está en uso. Elige otro.") # [cite: 54]

    usuario_actual = db.query(Usuario).filter(Usuario.nombre_usuario == username_test).first()
    
    if usuario_actual:
        titulo_album = "Thriller"
        medio_album = MedioEnum.CD
        
        album_duplicado = db.query(Album).filter(
            Album.usuario_id == usuario_actual.id,
            Album.titulo == titulo_album,
            Album.medio == medio_album
        ).first()
        
        if not album_duplicado:
            nuevo_album = Album(
                titulo=titulo_album, 
                año=1982, 
                descripcion= "Álbum clásico", 
                medio=medio_album,
                usuario_id=usuario_actual.id
            )
            db.add(nuevo_album)
            db.commit()
            print(f"Álbum '{titulo_album}' agregado correctamente.")
        else:
            print(f"Error: El usuario ya tiene el álbum '{titulo_album}' registrado en formato {medio_album.value}.") # [cite: 64]

finally:
    db.close()