from sqlalchemy import create_engine #type: ignore
from sqlalchemy.orm import declarative_base, sessionmaker #type: ignore

DATABASE_URL = "mysql+pymysql://root:@localhost:3306/musigest"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()