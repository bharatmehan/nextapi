from nextapi import NextAPI
from nextapi.exceptions import HTTPException
import uvicorn

app = NextAPI()

@app.get("/")
def main():
    try:
        return "Hello from NextAPI!"
    except Exception as e:
        raise HTTPException(status_code=500, detail="Something went wrong")


@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="debug")
