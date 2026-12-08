# Short URL

# Локальный запуск

```pip install -r requirements.txt```

```uvicorn main:app --reload```


# Docker

```docker build -t url-shortener .```

```docker run -d -p 8000:80 -v url_data:/app/data --name url-app url-shortener```

```docker ps```
