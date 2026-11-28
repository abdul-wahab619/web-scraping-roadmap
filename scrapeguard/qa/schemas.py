from pydantic import BaseModel, Field, HttpUrl, ConfigDict
from typing import Literal


class Product(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1)

    price: float = Field(gt=0)

    rating: float = Field(ge=0, le=5)

    availability: Literal["In Stock", "Out of Stock"]

    product_url: HttpUrl

    category: str = Field(min_length=1)
