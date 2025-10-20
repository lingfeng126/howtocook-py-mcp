FROM python:3.12-alpine3.22
COPY . /app

WORKDIR /app
RUN pip install --no-cache-dir -r /app/requirements.txt

CMD ["python", "-m", "src.app"]

