import os
from fastapi import FastAPI

app = FastAPI(title='Logs API')


# show logs from homework-api
@app.get('/logs')
def get_logs():
    if not os.path.exists('/logs/app.log'):
        return []
    with open('/logs/app.log') as file:
        return file.read().splitlines()
