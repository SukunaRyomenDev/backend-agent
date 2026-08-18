# AtlasOps Dashboard

El repositorio contiene un dashboard empresarial modular para registrar automatizaciones internas.

- `backend/`: microbackend FastAPI del dominio Administración (PostgreSQL, SQLAlchemy y Alembic).
- `frontend/`: shell Angular 20+ cuyo primer microfrontend es Administración, cargado bajo una ruta lazy.
- Los siguientes departamentos se incorporan como nuevos microbackends y *features* Angular sin acoplarse al módulo actual.

## Ejecución

1. Copiar `backend/.env.example` a `backend/.env` para ejecutar la API directamente e ingresar la contraseña de PostgreSQL en `DATABASE_URL`.
2. Levantar PostgreSQL y la API: `docker compose up --build` (API en `http://localhost:9001`).
3. En otra terminal: `cd frontend`, `npm install`, `npm start`.
4. Abrir `http://localhost:4201`. Swagger: `http://localhost:9001/docs`.

Antes de registrar automatizaciones, crear departamentos por `POST /api/v1/administration/departments`, por ejemplo `{"name":"Tecnología","slug":"tecnologia"}`.

El microbackend RBAC está disponible bajo `/api/v1/rbac`, con login por token en `/auth/login` y perfil autorizado en `/auth/me`. Configura `JWT_SECRET` con un valor seguro antes de desplegar. La base por defecto es `portal-autama` y el esquema es `"portal-autama"`.
