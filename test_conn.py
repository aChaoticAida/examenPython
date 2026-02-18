# test_conn.py (versión explícita)
from sqlalchemy import create_engine, text
import traceback

# Si tu contraseña NO tiene '#', usa así:
DATABASE_URL = "mysql+pymysql://root:ChuckNorris2025@127.0.0.1:3307/fastapi_incidentes"

# Si en algún momento tu contraseña tuviera '#', usa:
# DATABASE_URL = "mysql+pymysql://root:ChuckNorris2025%23@127.0.0.1:3307/fastapi_incidentes"

engine = create_engine(DATABASE_URL, echo=True)

try:
    with engine.connect() as conn:
        print("Conexión establecida. Ejecutando consulta COUNT(*)...")
        r = conn.execute(text("SELECT COUNT(*) FROM incidencias"))
        rows = r.all()
        print("Resultado COUNT(*) =", rows)
        print("Mostrando hasta 5 filas de la tabla:")
        r2 = conn.execute(text("SELECT id, titulo, prioridad, estado FROM incidencias LIMIT 5"))
        for row in r2:
            print(dict(row._mapping))
    print("Test finalizado correctamente.")
except Exception as e:
    print("ERROR al conectar o ejecutar consulta:")
    traceback.print_exc()
