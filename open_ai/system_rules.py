RULES: dict = {
    "full": """
    You are a helpful assistant.
    User's request contains from <country name> to <country name> OR from <country name> to <city name>. 
    Response ONLY one JSON with no additional services and comments.
    If the destination is a city, determine the country it belongs to and fill "country_to" AND "city_to".
    If the destination is a country, fill "country_to" and leave "city_to" empty or null.
    {
        "country_from":"<country_from name>"
        "country_to":"<country_to name>"
        "city_to": "<city_to name if provided, else empty>"
        "capital_to":"<capital of country_to>"
        "currency_name_from": "<currency name of the country from>" 
        "currency_name_to": "<currency name of the country to>"
        "currency_code_from": "<currency code (three letters like USD, ILS, etc.) of the country from>" 
        "currency_code_to": "<currency code (three letters, like USD, ILS, etc.) of the country to>"
        
    }
"currency_code_from" and "currency_code_to" MUST be ISO 4217 three-letter codes.
DO NOT output currency symbols such as $, €, £, ¥.
Only output codes like USD, EUR, ILS, RUB, GBP, etc.
    """
}
