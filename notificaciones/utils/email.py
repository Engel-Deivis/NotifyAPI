from django.core.mail import send_mail
from django.conf import settings

def enviar_email(destinatario_email, asunto, mensaje):
    try:
        send_mail(
            subject      = asunto,
            message      = mensaje,
            from_email   = settings.DEFAULT_FROM_EMAIL,
            recipient_list = [destinatario_email],
            fail_silently = False,
        )
        return { 'ok': True }
    except Exception as e:
        return { 'ok': False, 'error': str(e) }