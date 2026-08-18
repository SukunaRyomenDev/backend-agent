# Despliegue a producción

## Requisitos

- Docker Engine y Docker Compose v2.
- Un servidor PostgreSQL 15 o superior, accesible desde el microbackend.
- Dominio y proxy inverso con TLS (por ejemplo, Nginx o un balanceador cloud).

## Configuración

En el servidor, crea un archivo `.env` en la raíz del proyecto. No lo subas al repositorio:

```env
POSTGRES_PASSWORD=<contraseña-segura-de-postgres>
```

Crea también `backend/.env` desde `backend/.env.example` y reemplaza los valores de producción:

```env
DATABASE_URL=postgresql+psycopg://postgres:<contraseña-codificada>@<host-postgres>:5432/portal-autama
DB_SCHEMA=portal-autama
CORS_ORIGINS=https://dashboard.tu-dominio.com
JWT_SECRET=<secreto-largo-y-aleatorio>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=480
```

Si la contraseña contiene caracteres especiales, codifícala para una URL; por ejemplo, `@` se escribe como `%40`.

## Inicio

Construye e inicia los servicios:

```bash
docker compose up -d --build
```

El contenedor de la API ejecuta `alembic upgrade head` antes de iniciar FastAPI, creando o actualizando las tablas dentro del esquema PostgreSQL `"portal-autama"`.

## Frontend

Genera el bundle Angular:

```bash
cd frontend
pnpm install --frozen-lockfile
pnpm run build
```

Publica `frontend/dist/dashboard-shell/browser` mediante Nginx, CDN o el servicio de hosting elegido. Configura el proxy para enviar las solicitudes de API a `http://localhost:9001` y asegúrate de que `CORS_ORIGINS` coincida con la URL pública del frontend.

## Verificación

Comprueba el estado del microbackend tras el despliegue:

```bash
curl http://localhost:9001/health
```

Debe responder con un estado `ok`. La documentación de la API queda disponible en `/docs`; se recomienda restringirla en producción mediante el proxy o deshabilitarla si no es necesaria.

## Seguridad mínima

- Usa un `JWT_SECRET` único, largo y aleatorio.
- No publiques puertos de PostgreSQL hacia Internet.
- Usa HTTPS y restringe CORS al dominio real del frontend.
- Realiza respaldos periódicos de PostgreSQL y verifica su restauración.
