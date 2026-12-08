# ToDo Service

# Локальный запуск

```pip install -r requirements.txt```

```uvicorn main:app --reload```


# Docker

```docker build -t todo-service .```

```docker run -d -p 8000:80 -v todo_data:/app/data --name todo-app todo-service```

```docker ps```
