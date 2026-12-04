FROM python:3.12-slim

# Apply OS security patches available at build time
RUN apt-get update \
 && apt-get upgrade -y --no-install-recommends \
 && rm -rf /var/lib/apt/lists/*

# Run as a non-root user (a basic hardening step)
RUN useradd --uid 10001 --create-home appuser
WORKDIR /home/appuser

COPY app/ ./app/
USER appuser

ENV PORT=8080
EXPOSE 8080

CMD ["python", "-m", "app.main"]