#  Import LIBRARIES
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

#  Import FILES
from data.secret_db import secret_db

#   ______________________


router = APIRouter(prefix="/test", tags=["Test"])


def _get_secret_db() -> dict[str, int]:
    return secret_db


SecretB = Annotated[dict[str, int], Depends(dependency=_get_secret_db)]


#  DEPNDENCIES
def _get_user_id(db: SecretB, secret_key: str | None = None):
    if not secret_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="UNAUTHORISED")
    user_id = db.get(secret_key, None)
    if user_id:
        return user_id
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorised!!!")


# #  DEPNDENCIES
# def _get_user_id(secret_key: str | None = None) -> int:
#     if not secret_key:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="UNAUTHORISED")
#     return 1

UserId = Annotated[int, Depends(dependency=_get_user_id)]


# #  DEPENDENCIES
# def _get_user_id(secret_key: str | None = None) -> int:
#     if not secret_key:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="UNAUTHORISED")
#     return 1


# UserId = Annotated[int, Depends(dependency=_get_user_id)]


# router = APIRouter(prefix="/test", tags=["Test"], dependencies=Depends(dependency=_get_user_id))


@router.get("/home/{id)", summary="Test route!!!", description="This is test route.")
async def test_home(user_id: UserId, id: int, city: str | None = None) -> str:
    # async def test_home(id: int, city: str | None = None, user_id: int = Depends(dependency=_get_user_id)) -> str:
    return f"Home {id}, city {city}, user id {user_id}"


# @router.get(path="/home/{id}", summary="Test route!!!", description="This is test route.")
# async def test_home(id: int, city: str | None = None) -> str:
#     return f"Home {id}, city {city}"
