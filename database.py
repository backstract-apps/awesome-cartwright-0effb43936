

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-6408b60c5daa43b6b8cfd14c3dbbb419-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyMzE2OTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkY2Q4LTQ5MDEtN2MwOS1iN2I4LWJlMGJmNjcxZDNhYSJdfSwicnciOnsibnMiOlsiMDE5Y2RjZDgtNDkwMS03YzA5LWI3YjgtYmUwYmY2NzFkM2FhIl19fSwicmlkIjoiYjczZjVlMjQtNGZjZS00OTM5LThjOTEtYzdhMGY1NTQzYjIzIn0.L_z88RPU_kgaf9ID5Gyypbnuwm1n355GWU6hSemiVuBKeSLYYx4OZWi0vHFDoDmhAqR7Ki-NNI_lM_4VuALLAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

