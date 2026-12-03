FROM python:3.12-slim

# Run as a non-root user (a basic hardening step)
RUN useradd --uid 10001 --create-home appuser
WORKDIR /home/appuser

COPY app/ ./app/
USER appuser

ENV PORT=8080
EXPOSE 8080

CMD ["python", "-m", "app.main"]
