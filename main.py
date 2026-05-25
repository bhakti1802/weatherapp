from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Weather API Running"}

@app.get("/weather")
def get_weather():
    city = "Kolhapur"

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url)

    data = response.json()

    temperature = data["current_condition"][0]["temp_C"]

    return {
        "city": city,
        "temperature": temperature
    }
    