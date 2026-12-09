FROM python:3.12-slim

WORKDIR /backend

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD [ "fastapi", "dev", "backend/app/main.py", "--host", "0.0.0.0", "--port", "8000" ]