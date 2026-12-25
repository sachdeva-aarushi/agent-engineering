import pytest
from pydantic import ValidationError
from app.schemas import CreatorSearchFilters
def test_valid_filters():
    # Output: test passes without output.
    filters = CreatorSearchFilters(
            platforms = ["Youtube" , "Instagram"],
            niche = "fashion",
            location = "India",
            min_followers = 1000,
            max_followers = 10000,
            excluded_keywords = ["spam" , "fake"]
            )
    assert filters.platforms == ["Youtube" , "Instagram"]
    assert filters.niche == "fashion"
    assert filters.location == "India"
    assert filters.min_followers == 1000
    assert filters.max_followers == 10000
    assert filters.excluded_keywords == ["spam" , "fake"]
def test_invalid_follower_range():
    # Output: ValidationError.
    with pytest.raises(ValidationError):
        filters = CreatorSearchFilters(
                platforms = ["Youtube" , "Instagram"],
                niche = "fashion",
                location = "India",
                min_followers = 10000,
                max_followers = 1000,
                excluded_keywords = ["spam" , "fake"]
        )
        
def test_negative_min_followers():
    # Output: ValidationError.
    with pytest.raises(ValidationError):
        filters = CreatorSearchFilters(
            platforms = ["Youtube" , "Instagram"],
            niche = "fashion",
            location = "India",
            min_followers = -1000,
            max_followers = 10000,
            excluded_keywords = ["spam" , "fake"]
        )
def test_equal_follower_limits():
    # Output: test passes without output.
    filters = CreatorSearchFilters(
        platforms = ["Youtube" , "Instagram"],
        niche = "fashion",
        location = "India",
        min_followers = 5000,
        max_followers = 5000,
        excluded_keywords = ["spam" , "fake"]
    )
    assert filters.min_followers == 5000
    assert filters.max_followers == 5000

def test_missing_follower_limits():
    # Output: test passes without output.
    filters = CreatorSearchFilters(
        niche="fitness"
    )
    assert filters.min_followers is None
    assert filters.max_followers is None
    
