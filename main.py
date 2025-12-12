from contextlib import asynccontextmanager

from fastapi import FastAPI, Body, Request

from db import Base, engine, get_user_requests, get_request_data
from gemini_client import get_answer_from_gemini

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    print('Все таблицы созданы')
    yield

app = FastAPI(lifespan=lifespan)


@app.get("/requests")
def get_my_requests(request: Request):
    user_ip_address = request.client.host
    user_request = get_user_requests(ip_address=user_ip_address)
    return "Hello World"



@app.post("/requests")
def send_prompt(
        request: Request,
        prompt: str = Body(embed=True)
):
    user_ip_address = request.client.host
    answer = get_answer_from_gemini(prompt)
    get_request_data(
        ip_address=user_ip_address,
        prompt=prompt,
        response=answer
    )
    return {"answer": answer}