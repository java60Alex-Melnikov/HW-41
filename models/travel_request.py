from pydantic import BaseModel, model_validator

class TravelRequest(BaseModel):
    countryFrom: str
    countryTo: str | None = None
    cityTo: str | None = None
    iscapital: bool
    isweather: bool
    iscurrency: bool

    @model_validator(mode='after')
    def check_destination(self):
        if self.countryTo and self.cityTo:
            raise ValueError('Destination cannot be both country and city')
        if not self.countryTo and not self.cityTo:
            raise ValueError('Destination must be either country or city')
        return self