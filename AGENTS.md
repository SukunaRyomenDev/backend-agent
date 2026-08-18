# Orquestador Principal de Agentes (AGENTS.md)

Este repositorio coordina la colaboración entre tres agentes especializados: **DBA**, **Backend Developer** y **Frontend Developer**.

---

## 1. Mapeo de Roles y Delegación de Tareas

| Tipo de Tarea | Agente Responsable | Ámbito de Trabajo | Directivas |
| :--- | :--- | :--- | :--- |
| **Esquemas PostgreSQL, Modelos SQLAlchemy, Migraciones Alembic, Índices** | `Agente DBA` | `/backend/app/models/`, `/alembic/` | `database/AGENTS.md` |
| **Rutas FastAPI, DTOs Pydantic, Lógica de Negocio, Auth** | `Agente Backend` | `/backend/app/api/`, `/schemas/` | `backend/AGENTS.md` |
| **Vistas Angular, Componentes UI, Signals, Estilos** | `Agente Frontend` | `/frontend/src/` | `frontend/AGENTS.md` |
| **Nuevas Características Full-Stack** | `Orquestador Principal` | Todo el proyecto | Flujo de Integración (Sección 2) |

---

## 2. Protocolo de Integración Full-Stack (Workflow de 3 Capas)

Cuando se solicite una nueva funcionalidad que involucre persistencia de datos:

<Sequence>
  <Step title="Fase 1: DBA (Base de Datos)">
    El Agente DBA crea/actualiza los modelos SQLAlchemy en PostgreSQL y ejecuta la migración con Alembic.
  </Step>
  <Step title="Fase 2: Backend (API REST & Pydantic)">
    El Agente Backend crea los esquemas Pydantic basados en el modelo del DBA y expone los endpoints en FastAPI.
  </Step>
  <Step title="Fase 3: Frontend (UI Angular)">
    El Agente Frontend mapea las interfaces TypeScript a partir de los esquemas Pydantic e implementa los componentes en Angular.
  </Step>
</Sequence>