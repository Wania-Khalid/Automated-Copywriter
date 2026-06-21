import json
from models import MarketingCopy
def parse_response(response):
    try:
        data = json.loads(response)
        marketing_copy = MarketingCopy(
            headline=data.get("headline", ""),
            body=data.get("body", ""),
            cta=data.get("cta", "")
        )
        return marketing_copy
    except json.JSONDecodeError:
        marketing_copy = MarketingCopy(
            headline="",
            body=response,
            cta=""
        )
        return marketing_copy