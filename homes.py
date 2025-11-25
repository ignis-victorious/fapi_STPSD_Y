#
#  Import LIBRARIES
from fastapi import APIRouter, HTTPException, status

#  Import FILES
from data.fake_db import homes
from models.models import Home, HomeOut

#   ______________________


router = APIRouter(prefix="/homes", tags=["Home"])


@router.get(path="", summary="List of homes", description="This is a list of all the homes.")
async def get_homes() -> list[Home]:
    return homes


#  GET - Get home by id
@router.get(path="/{id}")
async def get_home(id: int) -> Home:
    for home in homes:
        if home.id == id:
            return home
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Home not found")


#  POST + return 201 status code + Pydantic model - {"id": 3, "city": "Madrid"}
@router.post(path="", status_code=status.HTTP_201_CREATED)
async def create_homes(home: Home) -> HomeOut:
    homes.append(home)
    home_out = HomeOut(id=home.id, city=home.city, active=False)
    return home_out


#  Endpoint - Path  Query Parameter
@router.get(path="/{id}", summary="Test route!!!", description="This is a test route.")
async def test_home(id: int, city: str | None = None) -> str:
    return f"Home {id}, {city}"
