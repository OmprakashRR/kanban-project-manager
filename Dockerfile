FROM node:20-slim AS frontend-build

WORKDIR /app/frontend

COPY frontend/package*.json ./
RUN npm ci

COPY frontend/ ./
RUN npm run build

FROM python:3.12-slim

WORKDIR /app

RUN python -m pip install --upgrade pip
RUN python -m pip install uv fastapi uvicorn[standard]

COPY backend/requirements.txt ./backend/requirements.txt
RUN python -m pip install -r backend/requirements.txt

COPY backend ./backend
COPY --from=frontend-build /app/frontend/out ./backend/static

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]

