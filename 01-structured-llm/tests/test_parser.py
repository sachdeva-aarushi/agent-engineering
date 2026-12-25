from app.parser import parse_creator_filters
from app.schemas import CreatorSearchFilters
def test_parse_creator_filters():
    # Output: a CreatorSearchFilters repr printed by pytest when the test runs.
    result = parse_creator_filters("Find Indian skincare creators on YouTube with 100k–500k followers. Exclude motivational creators.")
    assert isinstance(result, CreatorSearchFilters)
    assert result.niche == "skincare"
    assert result.min_followers == 100000
    print(result)