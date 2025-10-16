import operator
import asyncio
import time
import os
import dotenv
from typing import Annotated, Any, Dict, List
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from openai import AsyncOpenAI

# Load environment variables from .env file
dotenv.load_dotenv()

# Initialize OpenAI client
client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

class TravelPlannerState(TypedDict):
    # Input data
    destination: str
    duration_days: int
    
    # Parallel task results - using operator.add to append results
    weather_info: Annotated[list, operator.add]
    attractions_info: Annotated[list, operator.add]
    hotel_info: Annotated[list, operator.add]
    
    # Final output
    final_itinerary: Annotated[list, operator.add]
    
    # Execution tracking
    execution_log: Annotated[list, operator.add]

async def weather_lookup_node(state: TravelPlannerState) -> Dict[str, Any]:
    """Look up weather information for the destination"""
    start_time = time.time()
    print(f"[{start_time:.2f}] Starting weather lookup for {state['destination']}")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system", 
                    "content": "You are a weather expert. Provide a realistic 3-day weather forecast with temperatures, conditions, and recommendations for activities. Be specific and helpful for travel planning."
                },
                {
                    "role": "user", 
                    "content": f"Provide a detailed 3-day weather forecast for {state['destination']} including daily temperature, weather conditions, and activity recommendations."
                }
            ],
            max_tokens=300
        )
        
        weather_data = response.choices[0].message.content.strip()
        end_time = time.time()
        
        print(f"[{end_time:.2f}] Weather lookup completed in {end_time - start_time:.2f}s")
        
        return {
            "weather_info": [weather_data],
            "execution_log": [f"Weather lookup completed in {end_time - start_time:.2f}s"]
        }
        
    except Exception as e:
        end_time = time.time()
        error_msg = f"Weather lookup failed: {str(e)}"
        print(f"[{end_time:.2f}] {error_msg}")
        
        return {
            "weather_info": [f"Weather lookup failed: Unable to retrieve weather data"],
            "execution_log": [f"Weather lookup failed in {end_time - start_time:.2f}s"]
        }

async def attractions_search_node(state: TravelPlannerState) -> Dict[str, Any]:
    """Search for top attractions at the destination"""
    start_time = time.time()
    print(f"[{start_time:.2f}] Starting attractions search for {state['destination']}")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system", 
                    "content": "You are a travel expert. Provide the top attractions for a destination with practical information including opening hours, estimated visit duration, and proximity to each other. Be specific and helpful for itinerary planning."
                },
                {
                    "role": "user", 
                    "content": f"List the top 8-10 must-visit attractions in {state['destination']} with details about opening hours, recommended visit duration, and their relative locations/proximity to each other."
                }
            ],
            max_tokens=400
        )
        
        attractions_data = response.choices[0].message.content.strip()
        end_time = time.time()
        
        print(f"[{end_time:.2f}] Attractions search completed in {end_time - start_time:.2f}s")
        
        return {
            "attractions_info": [attractions_data],
            "execution_log": [f"Attractions search completed in {end_time - start_time:.2f}s"]
        }
        
    except Exception as e:
        end_time = time.time()
        error_msg = f"Attractions search failed: {str(e)}"
        print(f"[{end_time:.2f}] {error_msg}")
        
        return {
            "attractions_info": [f"Attractions search failed: Unable to retrieve attractions data"],
            "execution_log": [f"Attractions search failed in {end_time - start_time:.2f}s"]
        }

async def hotel_lookup_node(state: TravelPlannerState) -> Dict[str, Any]:
    """Look up hotel prices and recommendations"""
    start_time = time.time()
    print(f"[{start_time:.2f}] Starting hotel price lookup for {state['destination']}")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system", 
                    "content": "You are a travel booking expert. Provide hotel recommendations with realistic price ranges across different budget categories. Include location advantages and proximity to major attractions."
                },
                {
                    "role": "user", 
                    "content": f"Provide hotel recommendations for {state['destination']} across budget (under $100), mid-range ($100-250), and luxury ($250+) categories. Include approximate nightly rates, locations, and proximity to major attractions."
                }
            ],
            max_tokens=350
        )
        
        hotel_data = response.choices[0].message.content.strip()
        end_time = time.time()
        
        print(f"[{end_time:.2f}] Hotel lookup completed in {end_time - start_time:.2f}s")
        
        return {
            "hotel_info": [hotel_data],
            "execution_log": [f"Hotel lookup completed in {end_time - start_time:.2f}s"]
        }
        
    except Exception as e:
        end_time = time.time()
        error_msg = f"Hotel lookup failed: {str(e)}"
        print(f"[{end_time:.2f}] {error_msg}")
        
        return {
            "hotel_info": [f"Hotel lookup failed: Unable to retrieve hotel data"],
            "execution_log": [f"Hotel lookup failed in {end_time - start_time:.2f}s"]
        }

async def combine_itinerary_node(state: TravelPlannerState) -> Dict[str, Any]:
    """Combine all information into a comprehensive travel itinerary"""
    start_time = time.time()
    print(f"[{start_time:.2f}] Starting itinerary combination")
    
    # Gather all the collected information
    weather_data = state.get("weather_info", ["No weather data available"])[0]
    attractions_data = state.get("attractions_info", ["No attractions data available"])[0]
    hotel_data = state.get("hotel_info", ["No hotel data available"])[0]
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system", 
                    "content": f"You are an expert travel planner. Create a detailed {state['duration_days']}-day itinerary that optimally combines weather conditions, attraction visits, and accommodation recommendations. Consider travel time between locations, weather-appropriate activities, and logical sequencing."
                },
                {
                    "role": "user", 
                    "content": f"""Create a comprehensive {state['duration_days']}-day itinerary for {state['destination']} using this information:

WEATHER FORECAST:
{weather_data}

ATTRACTIONS INFORMATION:
{attractions_data}

HOTEL RECOMMENDATIONS:
{hotel_data}

Please create a day-by-day itinerary that:
1. Matches activities to weather conditions
2. Groups nearby attractions efficiently
3. Includes hotel recommendations based on location
4. Provides specific timing and logistics
5. Includes backup plans for weather contingencies"""
                }
            ],
            max_tokens=600
        )
        
        itinerary_data = response.choices[0].message.content.strip()
        end_time = time.time()
        
        print(f"[{end_time:.2f}] Itinerary combination completed in {end_time - start_time:.2f}s")
        
        return {
            "final_itinerary": [itinerary_data],
            "execution_log": [f"Itinerary combination completed in {end_time - start_time:.2f}s"]
        }
        
    except Exception as e:
        end_time = time.time()
        error_msg = f"Itinerary combination failed: {str(e)}"
        print(f"[{end_time:.2f}] {error_msg}")
        
        return {
            "final_itinerary": [f"Itinerary creation failed: Unable to combine travel data"],
            "execution_log": [f"Itinerary combination failed in {end_time - start_time:.2f}s"]
        }

def create_travel_planner_graph():
    """Create and configure the LangGraph for travel planning"""
    
    # Create the state graph
    builder = StateGraph(TravelPlannerState)
    
    # Add nodes for each task
    builder.add_node("weather_lookup", weather_lookup_node)
    builder.add_node("attractions_search", attractions_search_node)
    builder.add_node("hotel_lookup", hotel_lookup_node)
    builder.add_node("combine_itinerary", combine_itinerary_node)
    
    # Define the graph structure
    # Start with all three tasks running in parallel
    builder.add_edge(START, "weather_lookup")
    builder.add_edge(START, "attractions_search") 
    builder.add_edge(START, "hotel_lookup")
    
    # All parallel tasks feed into the combination step
    builder.add_edge("weather_lookup", "combine_itinerary")
    builder.add_edge("attractions_search", "combine_itinerary")
    builder.add_edge("hotel_lookup", "combine_itinerary")
    
    # End after combination
    builder.add_edge("combine_itinerary", END)
    
    # Compile the graph
    return builder.compile()

async def plan_trip(destination: str, duration_days: int = 3):
    """Main function to plan a trip using the LangGraph"""
    print(f"=== TRAVEL PLANNER AGENT - {destination.upper()} ({duration_days} DAYS) ===\n")
    
    overall_start = time.time()
    
    # Create the graph
    graph = create_travel_planner_graph()
    
    # Initial state
    initial_state = {
        "destination": destination,
        "duration_days": duration_days,
        "weather_info": [],
        "attractions_info": [],
        "hotel_info": [],
        "final_itinerary": [],
        "execution_log": []
    }
    
    # Execute the graph
    try:
        result = await graph.ainvoke(
            initial_state,
            {"configurable": {"thread_id": f"trip_planning_{int(time.time())}"}}
        )
        
        overall_end = time.time()
        total_time = overall_end - overall_start
        
        print(f"\n=== TRAVEL PLANNING COMPLETED ===")
        print(f"Total execution time: {total_time:.2f} seconds\n")
        
        # Display execution log
        print("=== EXECUTION LOG ===")
        for log_entry in result.get("execution_log", []):
            print(f"• {log_entry}")
        print()
        
        # Display the final itinerary
        print("=== YOUR COMPLETE TRAVEL ITINERARY ===\n")
        
        if result.get("final_itinerary"):
            print(result["final_itinerary"][0])
        else:
            print("No itinerary was generated.")
            
        print("\n" + "="*60)
        
        return result
        
    except Exception as e:
        print(f"Travel planning failed: {str(e)}")
        return None

async def plan_multiple_destinations():
    """Demonstrate planning multiple trips concurrently"""
    print("\n=== PLANNING MULTIPLE DESTINATIONS CONCURRENTLY ===\n")
    
    start_time = time.time()
    
    # Plan multiple trips concurrently
    destinations = ["Paris", "Tokyo", "New York"]
    
    planning_tasks = [
        plan_trip(dest, 3) for dest in destinations
    ]
    
    results = await asyncio.gather(*planning_tasks, return_exceptions=True)
    
    end_time = time.time()
    print(f"\nPlanned {len(destinations)} trips in {end_time - start_time:.2f} seconds total")
    
    return results

# Main execution
if __name__ == "__main__":
    # Single destination planning
    # asyncio.run(plan_trip("Paris", 3))
    
    # Uncomment to test multiple destinations
    asyncio.run(plan_multiple_destinations())
