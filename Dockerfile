FROM python:3.11.18

ENV ENV=production

WORKDIR /usr/src

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

COPY --parents alembic .
COPY alembic.ini .
COPY --parents app .
COPY dist.env.development .env.${ENV}

CMD ["sh", "-c", " alembic upgrade head && python -m uvicorn app.main:app --host 0.0.0.0 --port 8000"]