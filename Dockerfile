FROM python:3.14-alpine

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY calculadora.py .

RUN rm -rf venv

CMD ["python", "calculadora.py"]