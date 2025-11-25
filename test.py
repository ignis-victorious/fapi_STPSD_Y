#  Import LIBRARIES
from fastapi import APIRouter

#  Import FILES
#   ______________________


router = APIRouter(prefix="/test", tags=["Test"])


@router.get(path="/home/{id}", summary="Test route!!!", description="This is test route.")
async def test_home(id: int, city: str | None = None) -> str:
    return f"Home {id}, city {city}"
