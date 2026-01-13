# odoo_client.py
import xmlrpc.client
import config

common = xmlrpc.client.ServerProxy(f"{config.url}/xmlrpc/2/common")
uid = common.authenticate(config.db, config.username, config.password, {})

if not uid:
    raise Exception("Error de autenticación en Odoo")

models = xmlrpc.client.ServerProxy(f"{config.url}/xmlrpc/2/object")

def create_contact(vals):
    return models.execute_kw(config.db, uid, config.password,
                             'res.partner', 'create', [vals])

def update_contact(contact_id, vals):
    return models.execute_kw(config.db, uid, config.password,
                             'res.partner', 'write', [[contact_id], vals])

def list_contacts(limit=10, offset=0):
    return models.execute_kw(
        config.db, uid, config.password,
        'res.partner', 'search_read',
        [[]],  # dominio vacío = todos los contactos
        {
            'fields': ['id', 'name', 'email', 'phone'],
            'limit': limit,
            'offset': offset
        }
    )


def get_contact(contact_id):
    result = models.execute_kw(config.db, uid, config.password,
                               'res.partner', 'search_read',
                               [[['id', '=', contact_id]]],
                               {'fields': ['id', 'name', 'email', 'phone']})
    return result[0] if result else None