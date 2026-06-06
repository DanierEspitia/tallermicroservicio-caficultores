from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Modelo de datos que recibirá la API
class Recolector(BaseModel):
    nombre: str
    kilos_diarios: list[int]

# Endpoint solicitado por el taller
@app.post("/liquidar-pago")
def liquidar_pago(datos: Recolector):

    # Calcular total de kilos usando un ciclo
    total_kilos = 0

    for kilo in datos.kilos_diarios:
        total_kilos += kilo

    # Pago base
    pago_base = total_kilos * 600

    # Bonificaciones
    if total_kilos > 150:
        bono = 50000
    elif total_kilos > 100:
        bono = 20000
    else:
        bono = 0

    # Pago total
    pago_total = pago_base + bono

    return {
        "nombre": datos.nombre,
        "total_kilos": total_kilos,
        "pago_base": pago_base,
        "bono": bono,
        "pago_total": pago_total
    }