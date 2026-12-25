from pydantic import BaseModel , Field , model_validator
from typing import Optional as optional
class CreatorSearchFilters(BaseModel):
    # Output: CreatorSearchFilters instance, or ValidationError for invalid values.
    platforms : list[str] = Field(default_factory = list)
    niche : str = ""
    location : optional[str] = None
    min_followers : optional[int] = Field(default = None , ge =0)
    max_followers : optional[int] = Field(default = None , ge =0)
    excluded_keywords : list[str] = Field(default_factory = list)
    @model_validator(mode='after')
    def validate_followers(self):
        min_followers = self.min_followers
        max_followers = self.max_followers
        if min_followers is not None and max_followers is not None:
            if min_followers > max_followers:
                raise ValueError("min_followers cannot be greater than max_followers.")
        return self