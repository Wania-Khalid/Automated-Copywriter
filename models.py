from pydantic import BaseModel


class MarketingCopy(BaseModel):

    headline: str

    body: str

    cta: str