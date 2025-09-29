from google.adk.agents import Agent

agent = Agent(
    name = "Greeting_gent",
    model="gemini-2.0-flash",
    description="Greeting agent",
    instruction=""""
    Your are helpful assistant that greets the user.
    Ask for thr user's name and greet them by name.
    """
    
)
