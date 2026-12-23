FROM python:3.13-alpine AS builder

RUN python -m venv /venv

COPY requirements.txt .

RUN /venv/bin/pip install --no-cache-dir -r requirements.txt

FROM python:3.13-alpine

RUN adduser -D appuser

WORKDIR /app

COPY --from=builder /venv /venv

COPY app.py .

COPY templates ./templates

ENV PATH="/venv/bin:$PATH"

USER appuser

EXPOSE 5000

HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
    CMD wget -qO- http://127.0.0.1:5000/health || exit 1

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]