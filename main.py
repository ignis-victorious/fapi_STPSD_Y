#
#  Import LIBRARIES
from fastapi import FastAPI, HTTPException, status

#  Import FILES
from data.fake_db import homes
from models.models import Home, HomeOut

#   ______________________

app = FastAPI()


@app.get(path="/homes", summary="List of homes", description="This is a list of all the homes.")
async def get_homes() -> list[Home]:
    return homes


# @app.get(path="/homes", summary="List of homes", description="This is a list of all the homes.")
# async def get_homes() -> list[dict[str, int | str]]:
#     return homes


#  GET - Get home by id
@app.get(path="/home/{id)")
async def get_home(id: int) -> Home:
    for home in homes:
        if home.id == id:
            return home
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Home not found")


#  POST + return 201 status code + Pydantic model - {"id": 3, "city": "Madrid"}
@app.post(path="/homes", status_code=status.HTTP_201_CREATED)
async def create_homes(home: Home) -> HomeOut:
    homes.append(home)
    home_out = HomeOut(id=home.id, city=home.city, active=False)
    return home_out


# #  POST + return 201 status code - {"id": 3, "city": "Madrid"}
# @app.post(path="/homes", status_code=status.HTTP_201_CREATED)
# async def create_homes(home: dict[str, int | str]) -> dict[str, int | str]:
#     homes.append(home)
#     return home


#  Endpoint - Path  Query Parameter
@app.get(path="/test/home/{id}", summary="Test route!!!", description="This is a test route.")
async def test_home(id: int, city: str | None = None) -> str:
    return f"Home {id}, {city}"


# #  DELETE endpoint + raise an Error + return statusa code
# @app.delete(
#     path="/homes/{id)",
#     status_code=status.HTTP_204_NO_CONTENT,
#     responses={status.HTTP_410_GONE: {"description": "Home non existent"}},
# )

# async def delete_home(id: int):
#     for index, home in enumerate(homes):
#         if home["id"] == id:
#             homes.pop(index)
#             return
#             # return "Deleted!"
#         raise HTTPException(status_code=status.HTTP_410_GONE, detail="This home does not exist: it is already deleted")


#

# #  Endpoint - Path Parameter
# @app.get(path="/test/home/{id}", summary="Test route!!!", description="This is a test route.")
# async def test_home(id: int) -> str:
#     return f"Home {id}"

# #  Endpoint - No Parameter
# @app.get(path="/test/home", summary="Test route!!!", description="This is a test route.")
# async def test_home() -> str:
#     return "Home"


# @app.get(path="/")
# def read_root() -> dict[str, str]:
#     return {"Hello": "World"}


# @app.get(path="/items/{item_id}")
# def read_item(item_id: int) -> dict[str, int]:
#     return {"item_id": item_id}


# @app.get("/")
# def main():
#     return {"message": "Hello World"}


#
#  Import LIBRARIES
#  Import FILES
#   ______________________
