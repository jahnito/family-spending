from fastapi import FastAPI


app = FastAPI()


@app.get(
    path='/',
    response_model=dict,
    status_code=200,
)
async def index():
    return {'message': 'index page'}
