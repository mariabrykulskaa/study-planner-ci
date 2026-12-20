FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

COPY app ./app
USER 10001:10001
EXPOSE 8000

HEALTHCHECK --interval=3s --timeout=2s --start-period=3s --retries=8 \
  CMD ["python", "-c", "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:' + os.getenv('PORT', '8000') + '/health', timeout=1).close()"]

CMD ["python", "-m", "app.server"]
