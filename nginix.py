
import asyncio
from fastapi import FastAPI, Request, UploadFile
from fastapi.responses import StreamingResponse

app = FastAPI()


@app.get("/")
def root():
    return {"mssg": "hello from fastapi"}


@app.get("/headers")
def headers(request: Request):
    return {
        "client": request.client.host if request.client else None,
        "headers": dict(request.headers)
    }


@app.get("/stream")
async def stream():
    async def gen():
        for i in range(11):
            yield f"chunk {i}\n"
            await asyncio.sleep(1.5)

    return StreamingResponse(gen(), media_type="text/plain")


@app.get("/slow")
async def slow(seconds: int = 7):
    await asyncio.sleep(seconds)
    return {"slept": seconds}


@app.post("/upload")
async def upload(file: UploadFile):
    data = await file.read()
    return {
        "name": file.filename,
        "bytes": len(data)
    }



