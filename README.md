# E-commerce Chat AI API

API REST de e-commerce de zapatos con chat inteligente usando **FastAPI**, **SQLite**, **SQLAlchemy**, **Docker** y **Google Gemini**.

Este proyecto fue desarrollado siguiendo una arquitectura en capas tipo **Clean Architecture**, separando la lógica en **dominio**, **aplicación** e **infraestructura**. El sistema permite consultar productos y conversar con un asistente de IA que usa el inventario y el historial de conversación para responder de forma contextual.

---

## Características principales

- Listado de productos del e-commerce
- Consulta de producto por ID
- Chat con IA usando Google Gemini
- Historial de conversación por `session_id`
- Persistencia en base de datos SQLite
- Documentación automática con Swagger
- Ejecución local y con Docker
- Código documentado con docstrings en español

---

## Tecnologías utilizadas

- Python 3.11
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic
- Python Dotenv
- Google Generative AI
- Docker
- Docker Compose
- Pytest

---

## Arquitectura del proyecto

El proyecto está organizado en tres capas principales:

### Capa de Dominio
Contiene las entidades del negocio, las interfaces de repositorio y las excepciones del dominio.

### Capa de Aplicación
Contiene los DTOs y los servicios de aplicación que orquestan la lógica de negocio.

### Capa de Infraestructura
Contiene la API con FastAPI, la persistencia con SQLAlchemy, los repositorios concretos y la integración con Google Gemini.

---

## Estructura del proyecto

```text
e-commerce-chat-ai/
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── entities.py
│   │   ├── repositories.py
│   │   └── exceptions.py
│   ├── application/
│   │   ├── __init__.py
│   │   ├── dtos.py
│   │   ├── product_service.py
│   │   └── chat_service.py
│   └── infrastructure/
│       ├── __init__.py
│       ├── api/
│       │   ├── __init__.py
│       │   └── main.py
│       ├── db/
│       │   ├── __init__.py
│       │   ├── database.py
│       │   ├── models.py
│       │   └── init_data.py
│       ├── repositories/
│       │   ├── __init__.py
│       │   ├── product_repository.py
│       │   └── chat_repository.py
│       └── llm_providers/
│           ├── __init__.py
│           └── gemini_service.py
├── data/
│   └── ecommerce_chat.db
├── evidencias/
├── tests/
├── .env
├── .env.example
├── .gitignore
├── .dockerignore
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
├── README.md
└── requirements.txt
```

---

## Requisitos previos

Antes de ejecutar el proyecto debes tener instalado:

- Python 3.11
- Docker Desktop
- Git
- Una API key válida de Google Gemini

---

## Instalación local

### 1. Clonar el repositorio

```bash
git clone https://github.com/cadasaso/taller-topicos-ingenieria-de-software.git
cd taller-topicos-ingenieria-de-software
```

### 2. Crear entorno virtual

#### En Windows

```bash
py -3.11 -m venv venv
```

### 3. Activar entorno virtual

#### En PowerShell

```bash
.\venv\Scripts\Activate.ps1
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## Configuración de variables de entorno

Crea un archivo `.env` en la raíz del proyecto con este contenido:

```env
GEMINI_API_KEY=TU_API_KEY_REAL
DATABASE_URL=sqlite:///./data/ecommerce_chat.db
ENVIRONMENT=development
GEMINI_MODEL=gemini-2.5-flash
```

También puedes usar el archivo `.env.example` como plantilla.

> Importante: el archivo `.env` no debe subirse al repositorio.

---

## Ejecución local

Para correr la aplicación localmente:

```bash
uvicorn src.infrastructure.api.main:app --reload
```

Luego abre en el navegador:

```text
http://127.0.0.1:8000/docs
```

Ahí encontrarás la documentación Swagger de la API.

---

## Ejecución con Docker

### Construir y levantar contenedores

```bash
docker compose up --build -d
```

### Ver logs

```bash
docker compose logs
```

### Ver contenedores activos

```bash
docker ps
```

### Detener contenedores

```bash
docker compose down
```

---

## Endpoints principales

### `GET /`
Retorna información básica de la API.

### `GET /products`
Retorna la lista completa de productos disponibles.

### `GET /products/{product_id}`
Retorna un producto específico por su ID.

### `POST /chat`
Procesa un mensaje del usuario y genera una respuesta con IA.

Ejemplo de request:

```json
{
  "session_id": "sesion_prueba_001",
  "message": "Hola, busco zapatos para correr talla 42"
}
```

### `GET /chat/history/{session_id}`
Obtiene el historial de una sesión.

### `DELETE /chat/history/{session_id}`
Elimina el historial completo de una sesión.

### `GET /health`
Retorna el estado de salud de la aplicación.

---

## Base de datos

La aplicación utiliza SQLite como base de datos local.

Archivo de base de datos:

```text
data/ecommerce_chat.db
```

Tablas principales:

- `products`
- `chat_memory`

Al iniciar la aplicación por primera vez, se cargan productos iniciales automáticamente.

---

## Evidencias del taller

Dentro de la carpeta `evidencias/` se incluyen las capturas solicitadas:

- `01-swagger-ui.png`
- `02-docker-logs.png`
- `03-docker-running.png`
- `04-api-call-products.png`
- `05-api-call-chat.png`
- `06-database.png`

---

## Pruebas rápidas recomendadas

### Probar productos

En Swagger ejecuta:

```text
GET /products
```

### Probar chat

En Swagger ejecuta:

```text
POST /chat
```

con un body como este:

```json
{
  "session_id": "sesion_prueba_001",
  "message": "Hola, busco zapatos para correr talla 42"
}
```

### Probar historial

Luego consulta:

```text
GET /chat/history/sesion_prueba_001
```

---

## Testing

Si agregas pruebas con Pytest, puedes ejecutarlas con:

```bash
pytest
```

---

## Consideraciones importantes

- El archivo `.env` debe mantenerse fuera del repositorio.
- La API key de Gemini debe ser válida.
- El código está documentado con docstrings en español.
- La aplicación puede ejecutarse tanto localmente como con Docker.
- El puerto por defecto de la API es `8000`.

---

## Autor

Proyecto desarrollado como parte del taller de **Construcción de E-commerce con Chat IA**.

Universidad EAFIT.

Autor: Carlos Sanchez

Repositorio: https://github.com/cadasaso/taller-topicos-ingenieria-de-software.git

---

## Estado del proyecto

Proyecto funcional con:

- API REST operativa
- Swagger disponible
- Productos cargados en SQLite
- Chat con IA funcionando
- Historial de conversación persistente
- Docker configurado
- Evidencias generadas