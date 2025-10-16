# Running AI Agents Asynchronously with asyncio

## 1. What is asyncio?

asyncio is Python's built-in library for writing asynchronous programs.

Instead of running tasks one after another (synchronous), it lets you run tasks that can pause and resume (like waiting for a network call) without blocking the whole program.

Think of it as:
👉 "Do Task A, while waiting, I can start Task B."

---

## 2. Key Concepts

- **Coroutine**: A special function defined with `async def`. It can pause itself with `await`.
- **Event loop**: A scheduler that runs coroutines and switches between them.
- **Task**: A wrapper around a coroutine that runs in the event loop.

- The asyncio methods that we used as part of this repo:
  - `asyncio.run()`: Start the event loop and run a coroutine.
  - `asyncio.sleep()`: Non-blocking sleep (pauses the coroutine, but not the whole program).
  - `asyncio.gather()`: Run multiple coroutines concurrently and wait for all to finish.
  - `asyncio.create_task()`: Schedule a coroutine to run in the background as a Task.
  - `asyncio.get_event_loop()`: Get the current event loop.

- There are many more advanced methods in asyncio for fine-tuned control like:
  - `asyncio.wait()` - wait for multiple tasks with more options
  - `asyncio.as_completed()` - iterate over tasks as they finish
  - `asyncio.shield()` - protect a task from cancellation
  - `asyncio.timeout()` - set timeouts on coroutines
  
- For more details, see the [official asyncio docs](https://docs.python.org/3/library/asyncio.html).

---

## 3. Dependencies and Setup

Install the required packages from `requirements.txt`:

```bash
pip install openai python-dotenv langgraph langchain-core typing-extensions
```

For AI examples, you'll need:
1. OpenAI API key in a `.env` file:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

---

## 4. Simple Example: Sync vs Async (from workspace)

### Synchronous Version (`1.simple_example_sync.py`)
```python
import time

def boil_water():
    print("Boiling water...")
    time.sleep(10)
    print("Water boiled!")

def chop_veggies():
    print("Chopping veggies...")
    time.sleep(5)
    print("Veggies chopped!")

def heat_sauce():
    print("Heating sauce...")
    time.sleep(3)
    print("Sauce heated!")

def main():
    print("Starting salad preparation...")
    start = time.time()
    boil_water()
    chop_veggies()
    heat_sauce()
    end = time.time()
    print("Salad is ready!")
    print(f"Total time taken: {end - start:.2f} seconds")

main()
```

### Asynchronous Version (`2.example_with_gather.py`)
```python
import asyncio

async def boil_water():
    print("Boiling water...")
    await asyncio.sleep(10)
    print("Water boiled!")

async def chop_veggies():
    print("Chopping veggies...")
    await asyncio.sleep(5)
    print("Veggies chopped!")

async def heat_sauce():
    print("Heating sauce...")
    await asyncio.sleep(3)
    print("Sauce heated!")

async def main():
    print("Starting salad preparation...")
    start = asyncio.get_event_loop().time()
    await asyncio.gather(
        boil_water(),
        chop_veggies(),
        heat_sauce()
    )
    end = asyncio.get_event_loop().time()
    print("Salad is ready!")
    print(f"Total time taken: {end - start:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())
```

📌 **What happens here:**
- **Sync:** Each step (boil, chop, heat) runs one after another, blocking the program. Total time ≈ 10 + 5 + 3 = 18 seconds.
- **Async:** All steps start together. Each finishes as soon as its delay is up. Total time ≈ max(10, 5, 3) = 10 seconds. Steps overlap, so the salad is ready much faster!

---

## 5. Real-World Example: AI Agents with AsyncIO (`3.asyncio_for_agents.py`)

This example demonstrates how asyncio can dramatically improve the performance of AI agents that need to call multiple tools concurrently.

```python
import asyncio
import time
from openai import AsyncOpenAI

async def search_tool(query):
    """Simulate a search by asking OpenAI to provide search results"""
    print(f"Starting search for: {query}")
    # AI call to search for information
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Search for: {query}"}],
        max_tokens=150
    )
    return f"Search result for '{query}': {response.choices[0].message.content}"

async def summarize_tool(text):
    """Use OpenAI to summarize text"""
    print(f"Starting summarization")
    # AI call to summarize text
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Summarize: {text}"}],
        max_tokens=100
    )
    return f"Summary: {response.choices[0].message.content}"

async def translate_tool(text, lang="fr"):
    """Use OpenAI to translate text"""
    print(f"Starting translation to {lang}")
    # AI call to translate text
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": f"Translate to {lang}: {text}"}],
        max_tokens=150
    )
    return f"Translated to {lang}: {response.choices[0].message.content}"

async def run_tools():
    # Run all tools concurrently
    results = await asyncio.gather(
        search_tool("latest AI trends in 2024"),
        summarize_tool("Long article about AI developments..."),
        translate_tool("AI is changing the world", "es")
    )
    return results
```

🚀 **Performance Benefits:**
- **Without asyncio:** Each AI call waits for the previous one → 3+ seconds total
- **With asyncio:** All AI calls run concurrently → ~1 second total (fastest call determines total time)

---

## 6. Customer Support Analysis (`4.customer_support_analysis.py`)

This example shows how to analyze customer support chats using multiple AI tools concurrently for comprehensive insights.

```python
async def generate_summary(chat_text):
    """Generate a summary of the customer support chat"""
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "system", 
            "content": "Summarize this customer support conversation"
        }, {
            "role": "user", 
            "content": chat_text
        }]
    )
    return f"Summary: {response.choices[0].message.content}"

async def extract_keywords(chat_text):
    """Extract key topics and keywords from the conversation"""
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "system", 
            "content": "Extract important keywords and topics"
        }, {
            "role": "user", 
            "content": chat_text
        }]
    )
    return f"Keywords: {response.choices[0].message.content}"

async def analyze_sentiment(chat_text):
    """Analyze the sentiment of the conversation"""
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "system", 
            "content": "Analyze the sentiment of this conversation"
        }, {
            "role": "user", 
            "content": chat_text
        }]
    )
    return f"Sentiment: {response.choices[0].message.content}"

async def analyze_customer_support_chat():
    chat_conversation = """
    Customer: Hi, I'm having trouble with my order...
    Agent: I'm sorry to hear that. Let me help you...
    """
    
    # Run all analysis tools concurrently
    results = await asyncio.gather(
        generate_summary(chat_conversation),
        extract_keywords(chat_conversation),
        analyze_sentiment(chat_conversation)
    )
    
    return results
```

💡 **Use Case Benefits:**
- **Summary + Keywords + Sentiment** analysis happens simultaneously
- Perfect for real-time customer support analytics
- Scales to analyze multiple chats concurrently

---

## 7. Advanced: Travel Planner with LangGraph (`5.travel_planner_langgraph.py`)

This example demonstrates a sophisticated travel planning agent using LangGraph and asyncio for complex workflows.

![alt text](image.png)

```python
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

class TravelPlannerState(TypedDict):
    destination: str
    duration_days: int
    weather_info: list
    attractions_info: list
    hotel_info: list
    final_itinerary: list

async def weather_lookup_node(state):
    """Look up weather information concurrently"""
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "user", 
            "content": f"Weather forecast for {state['destination']}"
        }]
    )
    return {"weather_info": [response.choices[0].message.content]}

async def attractions_search_node(state):
    """Search for attractions concurrently"""
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "user", 
            "content": f"Top attractions in {state['destination']}"
        }]
    )
    return {"attractions_info": [response.choices[0].message.content]}

async def hotel_lookup_node(state):
    """Look up hotels concurrently"""
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "user", 
            "content": f"Hotel recommendations for {state['destination']}"
        }]
    )
    return {"hotel_info": [response.choices[0].message.content]}

def create_travel_planner_graph():
    builder = StateGraph(TravelPlannerState)
    
    # Add parallel nodes
    builder.add_node("weather_lookup", weather_lookup_node)
    builder.add_node("attractions_search", attractions_search_node)
    builder.add_node("hotel_lookup", hotel_lookup_node)
    builder.add_node("combine_itinerary", combine_itinerary_node)
    
    # All three tasks run in parallel
    builder.add_edge(START, "weather_lookup")
    builder.add_edge(START, "attractions_search")
    builder.add_edge(START, "hotel_lookup")
    
    # Then combine results
    builder.add_edge("weather_lookup", "combine_itinerary")
    builder.add_edge("attractions_search", "combine_itinerary")
    builder.add_edge("hotel_lookup", "combine_itinerary")
    builder.add_edge("combine_itinerary", END)
    
    return builder.compile()
```

🏗️ **Architecture Benefits:**
- **Parallel execution** of weather, attractions, and hotel lookup
- **State management** with LangGraph for complex workflows
- **Scalable** to multiple destinations simultaneously

---

## 8. Where asyncio Shines

- **AI Agents & Tool Calling:** Running multiple AI model calls concurrently (search, summarize, translate)
- **Customer Support Analytics:** Parallel analysis of sentiment, keywords, and summaries
- **Travel Planning Agents:** Concurrent lookup of weather, attractions, and hotels
- Network requests (HTTP, WebSockets)
- Talking to databases asynchronously
- Chat servers, scrapers, bots
- Anything where you'd normally be waiting on I/O

---

## 9. Things to Watch Out For

- `await` can only be used inside an `async def` function.
- CPU-heavy work (like image processing, big loops) will block the event loop. For that, use threads or processes.
- Mixing blocking code (`time.sleep`) with asyncio will freeze everything. Always use async-friendly versions (`asyncio.sleep`).
- When working with AI APIs, always use async clients (like `AsyncOpenAI` instead of `OpenAI`).

---

## 10. Running the Examples

1. **Basic sync vs async:** 
   ```bash
   python 1.simple_example_sync.py
   python 2.example_with_gather.py
   ```

2. **AI Agents:**
   ```bash
   python 3.asyncio_for_agents.py
   ```

3. **Customer Support Analysis:**
   ```bash
   python 4.customer_support_analysis.py
   ```

4. **Travel Planner with LangGraph:**
   ```bash
   python 5.travel_planner_langgraph.py
   ```

---

## 11. Resources

- [Official asyncio docs](https://docs.python.org/3/library/asyncio.html)
- [Asyncio tutorial by Real Python](https://realpython.com/async-io-python/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
