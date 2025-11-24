#
#  Import LIBRARIES
from pydantic import BaseModel, Field, PositiveInt

#  Import FILES
#   ______________________


class Home(BaseModel):
    id: PositiveInt
    city: str = Field(
        default="Kyiv",
        min_length=1,
        max_length=20,
    )
