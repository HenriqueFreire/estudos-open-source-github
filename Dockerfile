FROM python:3.13-alpine

WORKDIR /app

COPY exercicios ./exercicios
COPY tests ./tests

RUN adduser -D -H appuser
USER appuser

CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
