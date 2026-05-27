# Proyecto Docker - Sistema de Seguridad Vial

Este proyecto demuestra una arquitectura básica con dos contenedores Docker:

1. **Backend API** construido con Python y FastAPI.
2. **Frontend Web** servido con Nginx.

## Objetivo

El objetivo del proyecto es presentar una arquitectura basada en contenedores para un sistema de monitoreo de seguridad vial (el cual es mi proyecto de grado), donde una interfaz web consume información desde una API.

## Tecnologías usadas

- Docker
- Docker Compose
- Python
- FastAPI
- Uvicorn
- Nginx
- HTML, CSS y JavaScript

## Estructura del proyecto

proyecto-docker-universidad/
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       └── main.py
├── frontend/
│   ├── Dockerfile
│   └── index.html
|   └── css/
|       └── index.css
├── docker-compose.yml
├── README.md
└── .gitignore

## Inicio del proyecto

Para iniciar el proyecto se ejecuta el siguiente comando de docker compose

- docker compose up --build

Para abrir el backend se debe ir a la siguiente ruta

-http://127.0.0.1:8000/

Para el frontend es la siguiente ruta

-http://127.0.0.1:8080/