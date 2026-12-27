# portal-horas-devops

Portal de disponibilidad de horas médicas para una red de centros de atención ambulatoria (datos 100% ficticios). Proyecto integrador DevOps con **Nginx (frontend + proxy `/api/`)**, **API Python/Flask**, **Docker Compose** y **GitHub Actions** con controles DevSecOps.

## Ejecución local
1. Copiar variables de entorno ficticias:
   ```bash
   cp .env.example .env
   ```
2. Validar configuración y levantar los servicios:
   ```bash
   docker compose config
   docker compose build
   docker compose up -d
   ```
3. Verificar estado y endpoints:
   ```bash
   docker compose ps
   curl -i http://localhost:8080/api/health
   curl -i http://localhost:8080/api/appointments
   ```
4. Monitoreo:
   ```bash
   docker logs portal-horas-frontend
   docker logs portal-horas-api
   docker stats --no-stream portal-horas-frontend portal-horas-api
   ```
5. Limpiar entorno:
   ```bash
   docker compose down --volumes
   ```