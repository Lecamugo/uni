# PostgreSQL Database Setup for SaludPeluda

This document provides instructions for setting up and managing the PostgreSQL database for the SaludPeluda application.

## Prerequisites

1. PostgreSQL installed on your system. Download from: https://www.postgresql.org/download/
2. Make sure PostgreSQL service is running
3. The Python package `psycopg2-binary` installed (`pip install psycopg2-binary`)

## Database Configuration

The database configuration is in `salud_peluda/settings.py`:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "salud_peluda",
        "USER": "postgres",
        "PASSWORD": "postgres",  # Change this to your actual PostgreSQL password
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

**Important**: Update the `PASSWORD` field with your actual PostgreSQL password.

## Setting Up the Database

### Automatic Setup

Run the provided setup script:

```
python setup_postgres.py
```

This script will:
1. Create the PostgreSQL database (`salud_peluda`)
2. Run all migrations

### Manual Setup

If you prefer to set up manually:

1. Create the PostgreSQL database:
   ```
   psql -U postgres -c "CREATE DATABASE salud_peluda;"
   ```

2. Run Django migrations:
   ```
   python manage.py migrate
   ```

## Migrating Data from SQLite (if needed)

If you need to migrate existing data from SQLite to PostgreSQL:

1. Temporarily change back to SQLite in settings.py
2. Dump your data:
   ```
   python manage.py dumpdata > data_dump.json
   ```
3. Change back to PostgreSQL in settings.py
4. Load your data:
   ```
   python manage.py loaddata data_dump.json
   ```

## Database Schema

The application uses the following models:

### Cliente (clientes app)
- Usuario (OneToOneField to User)
- Nombre, Apellido, Teléfono, Email, Dirección
- Fecha de registro, Activo

### Mascota (mascotas app)
- Cliente (ForeignKey)
- Nombre, Especie (Perro/Gato/etc.), Raza, Sexo
- Fecha de nacimiento, Peso, Color, Microchip
- Observaciones, Fecha registro, Activo

### CitaMedica (citas_medicas app)
- Cliente y Mascota (ForeignKeys)
- Fecha, Tipo (Consulta/Vacunación/etc.)
- Motivo, Observaciones, Diagnóstico, Tratamiento
- Estado (Pendiente/Confirmada/etc.), Costo
- Fechas de creación y actualización

### ServicioSpa (spa_peludo app)
- Nombre, Descripción, Precio
- Duración (minutos), Activo

### CitaSpa (spa_peludo app)
- Cliente y Mascota (ForeignKeys)
- Servicios (ManyToManyField to ServicioSpa)
- Fecha, Observaciones, Estado, Total
- Fechas de creación y actualización

### CustomUser, PetOwner, Pet, MedicalExamination (accounts app)
- Custom user model and related data models

## Common Database Operations

### Creating a Superuser
```
python manage.py createsuperuser
```

### Backing Up the Database
```
pg_dump -U postgres -d salud_peluda > backup_filename.sql
```

### Restoring from a Backup
```
psql -U postgres -d salud_peluda < backup_filename.sql
```

### Checking Database Connection
```python
python -c "import django; django.setup(); from django.db import connection; cursor = connection.cursor(); cursor.execute('SELECT version();'); print(cursor.fetchone())"
```
