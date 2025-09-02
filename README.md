# 🐕 Salud Peluda - Sistema Veterinario 🐱

## 📋 Descripción General
**Salud Peluda** es una aplicación web moderna basada en Django, diseñada para la gestión integral de una clínica veterinaria. El sistema incluye gestión de clientes, mascotas, citas médicas, servicios de spa y un sistema completo de autenticación, todo presentado con un diseño moderno y responsivo.

## ✨ Características Principales
- 🔐 **Sistema de Autenticación** - Login y registro de usuarios
- 📊 **Dashboard Interactivo** - Panel principal con resumen de actividades
- 👥 **Gestión de Clientes** - CRUD completo para clientes
- 🐾 **Registro de Mascotas** - Administración completa de mascotas
- 🏥 **Citas Médicas** - Programación y seguimiento de consultas veterinarias
- 💅 **Spa Peludo** - Gestión de servicios de spa y estética para mascotas
- 🎨 **Interfaz Moderna** - Diseño responsivo con loader animado de huellas
- 🚀 **Navegación Fluida** - SPA-like experience con loader global

## 🏗️ Estructura del Proyecto
```
saludpeluda/
├── manage.py
├── db.sqlite3
├── salud_peluda/          # Configuración principal
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── templates/
│   └── base.html          # Plantilla base con loader de huellas
├── dashboard/             # Panel principal
├── accounts/              # Autenticación de usuarios
├── clientes/              # Gestión de clientes
├── mascotas/              # Administración de mascotas
├── citas_medicas/         # Citas veterinarias
└── spa_peludo/            # Servicios de spa
```

## 🚀 Instalación y Configuración

### Prerrequisitos
- Python 3.8 o superior
- Django 5.2.2
- Entorno virtual (recomendado)

### Pasos de Instalación
1. **Clonar el repositorio:**
   ```bash
   git clone [repositorio]
   cd saludpeluda
   ```

2. **Crear y activar entorno virtual:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux/Mac
   source .venv/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install django
   ```

4. **Realizar migraciones:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Crear superusuario (opcional):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Ejecutar servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

7. **Acceder a la aplicación:**
   - Abrir navegador en: `http://127.0.0.1:8000/`

## 🎯 Funcionalidades Implementadas

### 🔐 Sistema de Autenticación (`accounts/`)
- Login de usuarios con validación
- Registro de nuevos usuarios
- Logout seguro
- Manejo de errores y mensajes informativos

### 📊 Dashboard (`dashboard/`)
- Panel principal con navegación
- Resumen de actividades
- Acceso rápido a todos los módulos

### 👥 Gestión de Clientes (`clientes/`)
- ✅ Listar todos los clientes
- ✅ Crear nuevo cliente
- ✅ Ver detalles del cliente
- ✅ Editar información del cliente
- ✅ Eliminar cliente (con confirmación)

### 🐾 Gestión de Mascotas (`mascotas/`)
- ✅ Listar todas las mascotas
- ✅ Registrar nueva mascota
- ✅ Ver perfil completo de mascota
- ✅ Editar información de mascota
- ✅ Eliminar mascota (con confirmación)
- 🔗 Vinculación automática con cliente propietario

### 🏥 Citas Médicas (`citas_medicas/`)
- ✅ Programar nuevas citas
- ✅ Listar citas programadas
- ✅ Ver detalles de la cita
- ✅ Editar citas existentes
- ✅ Cancelar citas
- 📅 Gestión de fechas y horarios

### 💅 Spa Peludo (`spa_peludo/`)
- ✅ Servicios de spa disponibles
- ✅ Agendar cita de spa
- ✅ Listar citas de spa
- ✅ Ver detalles del servicio
- ✅ Editar citas de spa
- 💰 Cálculo automático de costos

## 🎨 Características de Diseño

### 🌟 Loader Animado de Huellas
- Animación con huellas de perro y gato
- Loader global para navegación fluida
- Activación automática en formularios y enlaces
- Diseño responsive y moderno

### 🎯 Interfaz de Usuario
- **Framework:** Bootstrap 5.3.0
- **Iconos:** Font Awesome 6.4.0
- **Tipografía:** Google Fonts (Inter)
- **Colores:** Paleta azul moderna y profesional
- **Layout:** Sidebar responsivo con navegación intuitiva

### 📱 Responsive Design
- Adaptable a dispositivos móviles
- Sidebar colapsible
- Cards y formularios responsivos
- Navegación optimizada para touch

## 🛠️ Tecnologías Utilizadas
- **Backend:** Django 5.2.2
- **Base de Datos:** SQLite3 (desarrollo)
- **Frontend:** HTML5, CSS3, JavaScript
- **Framework CSS:** Bootstrap 5.3.0
- **Iconos:** Font Awesome 6.4.0
- **Fuentes:** Google Fonts (Inter)

## 📝 Modelos de Datos

### Cliente
- Nombre completo
- Email
- Teléfono
- Dirección
- Fecha de registro

### Mascota
- Nombre
- Especie (Perro, Gato, Otro)
- Raza
- Edad
- Peso
- Cliente propietario (ForeignKey)

### Cita Médica
- Mascota (ForeignKey)
- Fecha y hora
- Motivo de consulta
- Observaciones del veterinario
- Estado (Programada, Completada, Cancelada)

### Servicio Spa
- Nombre del servicio
- Descripción
- Precio
- Duración estimada

### Cita Spa
- Mascota (ForeignKey)
- Servicios seleccionados (ManyToMany)
- Fecha y hora
- Total a pagar
- Observaciones

## 🔧 Configuración Adicional

### Variables de Entorno
- `DEBUG`: Modo debug (True/False)
- `SECRET_KEY`: Clave secreta de Django
- `DATABASE_URL`: URL de base de datos (producción)

### Configuración de Medios
- Archivos estáticos en `/static/`
- Archivos de media en `/media/` (si se implementan)

## 🚀 Despliegue

### Para Producción
1. Configurar variables de entorno
2. Usar base de datos PostgreSQL o MySQL
3. Configurar servidor web (Nginx + Gunicorn)
4. Configurar HTTPS
5. Configurar archivos estáticos

## 🤝 Contribuciones
Este proyecto fue desarrollado como parte de un sistema de gestión veterinaria completo. Las contribuciones son bienvenidas siguiendo las mejores prácticas de Django.

## 📄 Licencia
Este proyecto es de uso educativo y profesional.

---

**🐕 Salud Peluda - Cuidando a tus mejores amigos 🐱**
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── templates
│       └── pets
│           └── pet_registration.html
├── medical
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── templates
│       └── medical
│           └── examination.html
├── services
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── templates
│       └── services
│           └── service_list.html
├── appointments
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── templates
│       └── appointments
│           └── appointment_schedule.html
├── static
│   └── css
│       └── style.css
└── README.md
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd salud_peluda
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```
   python manage.py migrate
   ```

5. Run the development server:
   ```
   python manage.py runserver
   ```

6. Access the application at `http://127.0.0.1:8000/`.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License.