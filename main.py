
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from db import SessionLocal, engine
import models, schemas
from security import create_access_token, get_password_hash, verify_password
from auth import get_current_user, fake_user_db



app = FastAPI(title="API Incidencias")


if fake_user_db["admin"]["hashed_password"] is None:
    fake_user_db["admin"]["hashed_password"] = get_password_hash("admin123")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/incidencias", response_model=list[schemas.IncidenciaOut])
def listar_incidencias(db: Session = Depends(get_db)):
    resultados = db.query(models.Incidencia).all()
    return resultados


@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_user_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario o contraseña incorrectos")
    access_token = create_access_token(data={"sub": form_data.username})
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/incidencias", response_model=schemas.IncidenciaOut, status_code=201)
def crear_incidencia(inc: schemas.IncidenciaCreate, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    nueva = models.Incidencia(
        titulo=inc.titulo,
        descripcion=inc.descripcion,
        prioridad=inc.prioridad,
        estado=inc.estado
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@app.get("/me")
def leer_me(current_user: dict = Depends(get_current_user)):
    return {"usuario": current_user["username"]}
