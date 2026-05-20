# API REST - Gestión de Estudiantes

Examen Final - Python API Developer

## Tecnologías
- Python
- FastAPI
- SQLite
- SQLAlchemy

## Instalación y ejecución

### 1. Clonar el repositorio
git clone https://github.com/Ludi-coder/examen_api_estudiantes.git
cd examen_api_estudiantes

### 2. Crear entorno virtual
python -m venv venv
venv\Scripts\activate

### 3. Instalar dependencias
pip install fastapi uvicorn sqlalchemy

### 4. Ejecutar la API
uvicorn main:app --reload

### 5. Ver documentación
Abrir en el navegador:
http://127.0.0.1:8000/docs

## Endpoints disponibles

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /students | Obtener todos los estudiantes |
| POST | /students | Crear un estudiante |
| GET | /students/{id} | Obtener estudiante por ID |
| PATCH | /students/{id} | Actualizar estudiante |
| DELETE | /students/{id} | Eliminar estudiante |
| POST | /students/bulk | Crear múltiples estudiantes |
| GET | /students/average | Promedio de notas |
| GET | /students/table | Tabla HTML de estudiantes |