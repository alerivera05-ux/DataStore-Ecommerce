FROM python:3.11-slim

# Directorio de trabajo
WORKDIR /app

# Copiar e instalar dependencias Python
# pymysql es puro Python, no necesita gcc ni libmysqlclient-dev
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Exponer puerto de FastAPI
EXPOSE 8000

# Comando de inicio (modo desarrollo con auto-reload)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
