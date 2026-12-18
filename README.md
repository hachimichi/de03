# De03 - Quan ly Users

## Chay local
pip install -r requirements.txt
python app.py

## Deploy Render
Build: pip install -r requirements.txt
Start: gunicorn app:app

## Chay Docker
docker compose up -d --build