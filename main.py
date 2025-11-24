from fastapi import FastAPI

app = FastAPI()


@app.get(path="/test/home", summary="Test route!!!", description="This is test route.")
async def test_home() -> str:
    return "Home"


# @app.get(path="/")
# def read_root() -> dict[str, str]:
#     return {"Hello": "World"}


# @app.get(path="/items/{item_id}")
# def read_item(item_id: int) -> dict[str, int]:
#     return {"item_id": item_id}


# @app.get("/")
# def main():
#     return {"message": "Hello World"}
