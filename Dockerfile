FROM python:3.12-slim

RUN apt-get update \
 && apt-get upgrade -y --no-install-recommends \
 && rm -rf /var/lib/apt/lists/*

RUN useradd --uid 10001 --create-home appuser
WORKDIR /home/appuser

COPY app/ ./app/
USER appuser

ENV PORT=8080
EXPOSE 8080

CMD ["python", "-m", "app.main"]
