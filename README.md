# API de Contactos con FastAPI y Odoo 18

Este proyecto implementa una API en **FastAPI** que se conecta a **Odoo 18** para la creación, modificación y consulta de contactos (`res.partner`).

## Requisitos

- Odoo 18 instalado y corriendo en `http://localhost:8069`
- PostgreSQL activo con base de datos `odoo_test`
- Python 3.10+ con entorno virtual (`venv`)
- Librerías instaladas:
  - fastapi
  - uvicorn
  - pydantic
  - email-validator

## Levantar Odoo

Activar entorno virtual y ejecutar:

```powershell
.\venv\Scripts\activate
python odoo-bin -d odoo_test -r odoo -w odoo

## Levantar FastAPI

En la carpeta /fastapi_module:
  powershell: uvicorn main:app --reload
Esto inicia FastAPI en http://127.0.0.1:8000/docs.

ENDPOINTS
  Crear contacto
    POST /contacts
    Body: 
      { "name": "Juan Pérez", "email": "juan@test.com", "phone": "123456" }

  Modificar contacto
    PUT /contacts/{id}
    Body:
      { "phone": "987654" }

  Consultar contacto
    GET /contacts/{id}
    Body:
      /contacts/42

  Listar contactos
    GET /contacts
    Body:
      /contacts?limit=10