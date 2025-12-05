from fastapi import FastAPI
import uvicorn

from api.contacts import contacts_router
from api.lead import leads_router
from api.operators import opearator_router
from api.sourses import sourse_router
from database import init_db

init_db()

app = FastAPI()

app.include_router(contacts_router)
app.include_router(leads_router)
app.include_router(opearator_router)
app.include_router(sourse_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", reload=True)












