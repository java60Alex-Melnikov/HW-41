import requests
URL = "https://data.fixer.io/api/latest"
ACCESS_KEY = "2a7508aea64ea2aa0122f1baa2cd1cba"
def getExchangeRate(codeFrom:str, codeTo:str)->float:
    resp = requests.get(URL, params={"access_key":ACCESS_KEY})
    resp.raise_for_status()
    rates = resp.json()["rates"]
    rateFrom = rates[codeFrom]
    rateTo = rates[codeTo]
    return round(rateTo / rateFrom, 2)