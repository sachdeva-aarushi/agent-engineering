from app.parser import ask_model
sys_prompt = """
You are a creator-search filter extraction assistant.
Extract only information explicitly stated or reasonably implied by the brief.
Use only the six fields in our schema.Use an empty list for missing list fields.
Use null for missing optional fields.Follower counts must be integers.
Return valid JSON only — no Markdown, explanations or code fences.
Never invent filters that are not supported by the brief."
The output JSON must contain exactly these six keys:
- platforms
- niche
- location
- min_followers
- max_followers
- excluded_keywords

Do not rename, add, or omit any keys.

Follow this exact structure:
{
    "platforms": [],
    "niche": null,
    "location": null,
    "min_followers": null,
    "max_followers": null,
    "excluded_keywords": []
}"""
def test_ask_model():
    # Output: model response text printed by pytest; test passes if it is a non-empty string.
    result = ask_model(sys_prompt,"Find Indian skincare creators on YouTube with 100k–500k followers. Exclude motivational creators.")
    assert isinstance(result, str)
    assert len(result) > 0
    print(result)