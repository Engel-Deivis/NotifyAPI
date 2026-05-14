# NotifyAPI — Sistema de Notificaciones Multicanal

NotifyAPI es una API robusta y escalable desarrollada con **Django** y **Django REST Framework** diseñada para gestionar y automatizar el envío de notificaciones a través de múltiples canales, inicialmente soportando **Email** y **WhatsApp**.

## 🚀 Características principales

- **Gestión de Destinatarios:** Almacenamiento centralizado de contactos con metadatos asociados.
- **Sistema de Plantillas:** Creación de plantillas dinámicas para mensajes consistentes y personalizados.
- **Multicanalidad:** Soporte integrado para envío vía Email y WhatsApp.
- **Seguimiento de Estado:** Monitoreo en tiempo real del ciclo de vida de cada notificación (Pendiente, Enviado, Fallido).
- **Arquitectura RESTful:** Endpoint limpios y bien documentados para una fácil integración.
- **Seguridad:** Autenticación de usuarios y protección de datos sensibles.

## 🛠️ Tecnologías utilizadas

- **Lenguaje:** Python 3.x
- **Framework Web:** Django 4.x
- **API:** Django REST Framework
- **Base de Datos:** SQLite (Desarrollo) / PostgreSQL (Producción)
- **Utilidades:** Envío de correos (Django Core) y simulación/integración de WhatsApp API.

## 📦 Instalación

1. Clona el repositorio:
   ```bash
   git clone https://github.com/Engel-Deivis/NotifyAPI.git
   cd NotifyAPI
   ```

2. Crea y activa un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Linux/Mac
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

4. Realiza las migraciones:
   ```bash
   python manage.py migrate
   ```

5. Inicia el servidor:
   ```bash
   python manage.py run localhost:8000
   ```

## 📋 Estructura del Proyecto

- `notificaciones/`: Lógica central de envío y registro de estados.
- `destinatarios/`: Gestión de perfiles y contactos.
- `plantillas/`: Administración de formatos de mensaje.
- `config/`: Configuraciones globales del proyecto.

---
Desarrollado por [Engel Deivis](https://github.com/Engel-Deivis)
