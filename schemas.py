
from pydantic import BaseModel, Field

class IncidenciaBase(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=150)
    descripcion: str
    prioridad: str
    estado: str

class IncidenciaCreate(IncidenciaBase):
    pass

class IncidenciaOut(IncidenciaBase):
    id: int
    class Config:
        orm_mode = True
