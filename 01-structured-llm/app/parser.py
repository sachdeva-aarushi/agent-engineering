import os
import requests
import json
from dotenv import load_dotenv
from app.schemas import CreatorSearchFilters
from pydantic import ValidationError
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "nvidia/nemotron-3-ultra-550b-a55b:free"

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

def ask_model(system_prompt :str, prompt:str) -> str:
    # Output: model response text, or "" with an error message on failure.
    headers = {"Authorization" : f"Bearer {API_KEY}" , "Content-Type" : "application/json"}
    payload = {"model" : MODEL , "messages":[{"role":"system","content" : system_prompt},{"role":"user","content" : prompt}]}
    timeout = 30
    try:
        if not API_KEY:
            raise ValueError("OPENROUTER_API_KEY is missing")
        response = requests.post(API_URL , headers = headers , json = payload , timeout = timeout)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    
    except requests.exceptions.JSONDecodeError as e:
        print(f"Error decoding JSON response: {e}")
        return ""
    except ValueError as e:
        print(f"ValueError: {e}")
        return ""
    except KeyError as e:
        print(f"KeyError: {e} - The expected key is missing in the response.")
        return ""
    except IndexError as e:
        print(f"IndexError: {e} - The expected index is out of range in the response.")
        return ""
    except requests.exceptions.RequestException as e:
        print(f"Error occurred while making the request: {e}")
        if e.response is not None:
            print("Response body:", e.response.text)
        return ""

def parse_creator_filters(prompt: str) -> CreatorSearchFilters:
    # Output: validated CreatorSearchFilters, or an empty/invalid JSON error.
    result = ask_model(sys_prompt,prompt)
    result_dict = json.loads(result)
    return CreatorSearchFilters.model_validate(result_dict)
    