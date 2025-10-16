import asyncio
import time
import os
import dotenv
from openai import AsyncOpenAI

# Load environment variables from .env file
dotenv.load_dotenv()

# Initialize OpenAI client
client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY")  # Make sure to set your API key
)

async def search_tool(query):
    """Simulate a search by asking OpenAI to provide search results"""
    print(f"[{time.time():.2f}] Starting search for: {query}")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a search engine. Provide relevant search results for the given query. Format your response as if you're returning search results."},
                {"role": "user", "content": f"Search for: {query}"}
            ],
            max_tokens=150
        )
        result = response.choices[0].message.content.strip()
        print(f"[{time.time():.2f}] Search done")
        return f"Search result for '{query}': {result}"
    except Exception as e:
        print(f"[{time.time():.2f}] Search failed: {e}")
        return f"Search failed for: {query}"

async def summarize_tool(text):
    """Use OpenAI to summarize text"""
    print(f"[{time.time():.2f}] Starting summarization")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a text summarizer. Provide a concise summary of the given text."},
                {"role": "user", "content": f"Summarize this text: {text}"}
            ],
            max_tokens=100
        )
        result = response.choices[0].message.content.strip()
        print(f"[{time.time():.2f}] Summary done")
        return f"Summary: {result}"
    except Exception as e:
        print(f"[{time.time():.2f}] Summarization failed: {e}")
        return f"Summarization failed for: {text[:20]}..."

async def translate_tool(text, lang="fr"):
    """Use OpenAI to translate text"""
    print(f"[{time.time():.2f}] Starting translation to {lang}")
    
    try:
        language_names = {
            "fr": "French",
            "es": "Spanish", 
            "de": "German",
            "it": "Italian",
            "pt": "Portuguese"
        }
        target_language = language_names.get(lang, lang)
        
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": f"You are a translator. Translate the given text to {target_language}."},
                {"role": "user", "content": f"Translate this text to {target_language}: {text}"}
            ],
            max_tokens=150
        )
        result = response.choices[0].message.content.strip()
        print(f"[{time.time():.2f}] Translation done")
        return f"Translated to {lang}: {result}"
    except Exception as e:
        print(f"[{time.time():.2f}] Translation failed: {e}")
        return f"Translation failed for: {text}"
 
async def run_tools():
    start = time.time()
    print(f"Started at {start:.2f}")
 
    # Test with more meaningful data
    results = await asyncio.gather(
        search_tool("latest AI trends in 2024"),
        summarize_tool("Artificial Intelligence is rapidly evolving with breakthroughs in machine learning, natural language processing, and computer vision. Large language models like GPT have transformed how we interact with AI systems, enabling more natural conversations and complex reasoning capabilities."),
        translate_tool("Artificial Intelligence is changing the world", "es")
    )

    #synchronous calls
    # results = []
    # results.append(await search_tool("latest AI trends in 2024"))
    # results.append(
    #     await summarize_tool("Artificial Intelligence is rapidly evolving with breakthroughs in machine learning, natural language processing, and computer vision. Large language models like GPT have transformed how we interact with AI systems, enabling more natural conversations and complex reasoning capabilities.")
    # )
    # results.append(await translate_tool("Artificial Intelligence is changing the world", "es"))

    end = time.time()
    total_time = end - start
    print(f"Finished at {end:.2f}")
    print(f"Total execution time: {total_time:.2f} seconds\n")
    
    for i, result in enumerate(results, 1):
        print(f"{i}. {result}\n")

# Main execution
if __name__ == "__main__":
    print("=== AsyncIO for AI Agents Demo ===")
    asyncio.run(run_tools())