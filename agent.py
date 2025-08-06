# import os
# import openai
# from tavily import TavilyClient

# openai.api_key = os.getenv("OPENAI_API_KEY")
# tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# def get_place_summary(place):
#     try:
#         result = tavily.search(query=f"budget-friendly places in {place}", search_depth="basic")
#         return result['results'][0]['content']
#     except:
#         return f"{place} is known for affordable markets, local culture, and historic sites."

# def generate_itinerary(place, budget):
#     try:
#         response = openai.ChatCompletion.create(
#             model="gpt-3.5-turbo",
#             messages=[
#                 {"role": "system", "content": "You're a travel planner AI."},
#                 {"role": "user", "content": f"Make a 2-day budget itinerary for {place} under {budget} INR."}
#             ]
#         )
#         return response.choices[0].message.content
#     except:
#         return f"Day 1: Visit local attractions in {place}. Enjoy street food. \nDay 2: Museum visit, park picnic."
import os
from dotenv import load_dotenv
from tavily import TavilyClient
from openai import OpenAI

load_dotenv()

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def get_travel_tips(place):
    response = tavily_client.search(query=f"Budget travel tips for {place}", search_depth="advanced", max_results=5)
    return " ".join([res['content'] for res in response['results']])

def generate_itinerary(place, budget, days):
    return f"""
    Day 1: Explore the heart of {place} — visit top landmarks, try street food, and experience local culture.  
    Day 2: Go sightseeing, shop for souvenirs, and enjoy a sunset view.  
    Day 3: Relax, revisit your favorite spots, and prepare to return with memories!
    """

