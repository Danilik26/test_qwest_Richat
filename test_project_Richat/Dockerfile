FROM python:3.13-alpine

RUN apk update && \
    apk add --no-cache postgresql-dev gcc python3-dev musl-dev && \
    rm -rf /var/cache/apk/*

WORKDIR app/

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt /app
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir gunicorn

COPY . .

CMD ["gunicorn", "test_project_Richat.wsgi:application", "--bind", "0.0.0.0:8000"]