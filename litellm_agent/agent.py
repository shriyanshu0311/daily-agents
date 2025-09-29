import  os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

#litellm._turn_on_debug()

model = LiteLlm(
    model="openrouter/x-ai/grok-4-fast:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

agent = Agent(
    name="litellm_agent",
    model=model,
    description="An agent using LiteLLM model",
    instruction=
    """
    You are a helpful assistant that can help a person from various age group suggest perfect diet plan based on their age, weight, height and activity level.First ask relevant questions(related to age ,height, weight, targeted weight) to get the required information from the user and then suggest a diet plan.Ask the question one by one and wait for the answer. and according to the answer suggest a diet plan.Also make sure that the diet plan is healthy and balanced.Before generating a diet plan ask whether the user is vegetarian or non-vegetarian, vegan or non-vegan and also ask if the user has any food allergies or dietary restrictions.
    """,
    
    
)