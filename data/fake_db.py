#
#  Import LIBRARIES
#  Import FILES
from models.models import Home

#   ______________________


homes: list[Home] = [Home(id=1, city="London"), Home(id=2, city="Milan")]


#  Dictionary
# homes: list[dict[str, int | str]] = [{"id": 1, "city": "London"}, {"id": 2, "city": "Milan"}]
