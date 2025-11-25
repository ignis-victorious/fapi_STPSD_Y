#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
from homes import router as homes_router
from test import router as test_router

#   ______________________

app = FastAPI()
app.include_router(router=homes_router)
app.include_router(router=test_router)


# @app.middleware("http")
# async def add_process_time_header(request: Request, call_next):
#     start_time = time.perf_counter()
#     response = await call_next(request)
#     process_time = time.perf_counter() - start_time
#     response. headers["X-Process-Time"] = str(process_time)
#     return response

#  Import LIBRARIES
#  Import FILES
#   ______________________
