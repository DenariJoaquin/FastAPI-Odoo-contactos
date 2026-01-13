# main.py
from fastapi import FastAPI, HTTPException
from schemas import ContactCreate, ContactUpdate
import odoo_client

app = FastAPI()

@app.post("/contacts")
def create_contact(contact: ContactCreate):
    contact_id = odoo_client.create_contact(contact.dict(exclude_unset=True))
    return {"id": contact_id, **contact.dict()}

@app.put("/contacts/{contact_id}")
def update_contact(contact_id: int, contact: ContactUpdate):
    success = odoo_client.update_contact(contact_id, contact.dict(exclude_unset=True))
    if not success:
        raise HTTPException(status_code=404, detail="Contacto no encontrado")
    return {"updated": True, "id": contact_id}

@app.get("/contacts/{contact_id}")
def get_contact(contact_id: int):
    contact = odoo_client.get_contact(contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contacto no encontrado")
    return contact

@app.get("/contacts")
def list_contacts(limit: int = 10):
    return odoo_client.list_contacts(limit=limit)
