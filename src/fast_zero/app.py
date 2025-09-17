from fastapi import FastAPI

# Cria a instância da aplicação FastAPI
app = FastAPI()


@app.get('/')
def read_root():
    return {'message': 'Hello World'}
