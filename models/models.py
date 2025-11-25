#
#  Import LIBRARIES
from pydantic import BaseModel, Field, PositiveInt

#  Import FILES
#   ______________________


class Home(BaseModel):
    id: PositiveInt
    city: str = Field(
        default="Milan", min_length=1, max_length=20, description="City where current residence is set at."
    )


class HomeOut(BaseModel):
    id: int
    city: str
    active: bool
