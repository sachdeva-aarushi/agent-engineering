import os
import requests
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "nvidia/nemotron-3-ultra-550b-a55b:free"

def ask_model(system_prompt :str, prompt:str) -> str:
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