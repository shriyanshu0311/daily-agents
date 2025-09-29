from typing import Optional
from datetime import datetime
from google.adk.agents import Agent
from google.adk.tools import google_search


def helper(action: str, query: Optional[str] = None) -> dict:
    """
    A combined tool:
    - If action="time", returns current time
    - If action="search", runs google_search with the query
    """
    if action == "time":
        return {"current_time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")}
    elif action == "search" and query:
        return google_search(query)
    else:
        return {"error": "Invalid action"}
       
root_agent = Agent (
    name = "tool_agent",
    model="gemini-2.0-flash",
    description="Tool agent",
    instruction=""""
    You are a helpful assistant that can use the following tools:
    -get_current_time
    -google_search
   """
   ,
   tools=[helper]
    
)