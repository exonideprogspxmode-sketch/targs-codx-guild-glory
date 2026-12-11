FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

WORKDIR /app

COPY requirements.txt ./
RUN python -m pip install --upgrade pip && python -m pip install -r requirements.txt

COPY . .

RUN useradd --create-home --shell /bin/bash exonide && chown -R exonide:exonide /app
USER exonide

EXPOSE 8080

CMD ["python", "-m", "app.main"]
