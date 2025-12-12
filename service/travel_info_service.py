import json

from fastapi import HTTPException
from api_services.exchange_rate_api import getExchangeRate
from api_services.weather_api import getWeather
from models.travel_request import TravelRequest
from models.travel_response import TravelResponse
from open_ai.chat_request import chatRequest
from open_ai.system_rules import RULES
from logger import logger
from utils.functions import extractJSON


def travel_full_info(countryFrom:str, countryTo:str | None = None, cityTo: str | None = None) -> TravelResponse:
   
    respDict = openAiAccess(countryFrom, countryTo)
    travelRequest = TravelRequest(
        countryFrom=countryFrom, 
        countryTo=countryTo,
        cityTo=cityTo, 
        iscapital=True, 
        iscurrency=True, 
        isweather=True
    )
    if travelRequest.cityTo:
        destination = travelRequest.cityTo
    else:
        destination = travelRequest.countryTo

    respDict = openAiAccess(countryFrom, destination)
    travelResp: TravelResponse = getResponse(travelRequest, respDict)
    return travelResp 

def openAiAccess(countryFrom:str, destination: str):
    messages: list[dict] = [
    {"role": "system", "content": RULES["full"]},
    {"role": "user", "content": f"from {countryFrom} to {destination}"}
]
    resp = chatRequest(messages)
    logger.debug("response from open-ai is %s", resp)
    respDict = extractJSON(resp, ["country_from", "country_to"])
    if not respDict:
        raise HTTPException(
            status_code=500,
            detail=f"Wrong response from OpenAI {resp}"
        )    
    logger.debug("response converted to dict is %s", respDict)
    return respDict                                           

def getResponse(travelRequest: TravelRequest, respDict:dict)->TravelResponse:
    weather_target = None
    if travelRequest.isweather:
        if travelRequest.cityTo and respDict.get("city_to"):
             weather_target = respDict["city_to"]
        elif travelRequest.countryTo:
             weather_target = respDict["capital_to"]
    
    return TravelResponse(
        countryFrom=respDict.get("country_from"),
        countryTo=respDict.get("country_to"),
        cityTo=respDict.get("city_to") if travelRequest.cityTo else None,
        capitalTo=respDict.get("capital_to") if travelRequest.iscapital else None,
        currencyCodeFrom=respDict.get("currency_code_from") if travelRequest.iscurrency else None,
        currencyCodeTo=respDict.get("currency_code_to") if travelRequest.iscurrency else None,
        currencyNameFrom=respDict.get("currency_name_from") if travelRequest.iscurrency else None,
        currencyNameTo=respDict.get("currency_name_to") if travelRequest.iscurrency else None,
        weatherTo=getWeather(weather_target) if weather_target else None,
        exchangeRate=getExchangeRate(respDict.get("currency_code_from"), respDict.get("currency_code_to")) if travelRequest.iscurrency else None
    )
    
def travel_info(travelRequest: TravelRequest):
    if travelRequest.cityTo:
        destination = travelRequest.cityTo
    else:
        destination = travelRequest.countryTo
        
    respDict = openAiAccess(travelRequest.countryFrom, destination)
    return getResponse(travelRequest, respDict)