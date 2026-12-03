"""Primera API REST del proyecto AndesCode HelpDesk (HD-004.1)."""

from fastapi import FastAPI

app = FastAPI(title="AndesCode HelpDesk API")


@app.get("/")
def inicio():
    """Devuelve un mensaje para comprobar que la API funciona."""
    return {
        "mensaje": "Bienvenido a AndesCode HelpDesk API",
        "estado": "operativo",
    }


@app.get("/saludo/{nombre}")
def saludar(nombre: str):
    """Devuelve un saludo personalizado usando un parámetro de ruta."""
    return {"mensaje": f"Hola, {nombre}. Bienvenida a AndesCode."}
