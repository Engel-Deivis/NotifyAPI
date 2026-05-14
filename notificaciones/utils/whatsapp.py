import requests
from django.conf import settings

def enviar_whatsapp(telefono, mensaje):
    try:
        url     = f'{settings.WHATSAPP_API_URL}/{settings.WHATSAPP_PHONE_ID}/messages'
        headers = {
            'Authorization': f'Bearer {settings.WHATSAPP_TOKEN}',
            'Content-Type':  'application/json',
        }
        payload = {
            'messaging_product': 'whatsapp',
            'to':      telefono,
            'type':    'text',
            'text':    { 'body': mensaje },
        }
        res  = requests.post(url, json=payload, headers=headers)
        data = res.json()

        if res.status_code == 200:
            return { 'ok': True, 'message_id': data.get('messages', [{}])[0].get('id') }
        return { 'ok': False, 'error': data.get('error', {}).get('message', 'Error desconocido') }
    except Exception as e:
        return { 'ok': False, 'error': str(e) }