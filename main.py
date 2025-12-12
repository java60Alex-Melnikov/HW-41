from fastapi import FastAPI, Depends
from exceptions.handlers import registerExceptionHandlers
from middleware.validation import validation_middleware
from models.travel_request import TravelRequest
from models.travel_response import TravelResponse
from service.travel_info_service import travel_full_info, travel_info
from middleware.security import verify_user, verify_admin
from service.stats_service import get_stats

app = FastAPI()
app.middleware("http")(validation_middleware)
registerExceptionHandlers(app)

@app.get("/travel/info", response_model=TravelResponse)
async def travelInfoGetHandler(countryFrom:str, countryTo:str | None = None, cityTo: str | None = None, username: str = Depends(verify_user)):
    return travel_full_info(countryFrom, countryTo, cityTo)

@app.post("/travel/info", response_model=TravelResponse)
async def travelInfoPostHandler(travelRequest: TravelRequest, username: str = Depends(verify_user)):
    return travel_info(travelRequest)

@app.get("/users/statistics")
async def usersStatisticsHandler(username: str = Depends(verify_admin)):
    return get_stats()