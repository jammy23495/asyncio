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

async def generate_summary(chat_text):
    """Generate a summary of the customer support chat"""
    print(f"[{time.time():.2f}] Starting chat summary generation")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a customer support analyst. Summarize the customer support conversation highlighting the main issue, resolution steps taken, and outcome."},
                {"role": "user", "content": f"Summarize this customer support chat:\n\n{chat_text}"}
            ],
            max_tokens=200
        )
        result = response.choices[0].message.content.strip()
        print(f"[{time.time():.2f}] Summary generation completed")
        return f"Chat Summary: {result}"
    except Exception as e:
        print(f"[{time.time():.2f}] Summary generation failed: {e}")
        return f"Summary generation failed"

async def extract_keywords(chat_text):
    """Extract key topics and keywords from the customer support chat"""
    print(f"[{time.time():.2f}] Starting keyword extraction")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a text analysis expert. Extract the most important keywords and topics from the customer support conversation. Focus on products, issues, emotions, and resolution terms. Return as a comma-separated list."},
                {"role": "user", "content": f"Extract keywords from this customer support chat:\n\n{chat_text}"}
            ],
            max_tokens=150
        )
        result = response.choices[0].message.content.strip()
        print(f"[{time.time():.2f}] Keyword extraction completed")
        return f"Keywords: {result}"
    except Exception as e:
        print(f"[{time.time():.2f}] Keyword extraction failed: {e}")
        return f"Keyword extraction failed"

async def analyze_sentiment(chat_text):
    """Analyze the sentiment of the customer support chat"""
    print(f"[{time.time():.2f}] Starting sentiment analysis")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a sentiment analysis expert. Analyze the overall sentiment of this customer support conversation. Consider both customer and agent emotions. Provide: 1) Overall sentiment (Positive/Negative/Neutral), 2) Customer satisfaction level (High/Medium/Low), 3) Key emotional indicators."},
                {"role": "user", "content": f"Analyze sentiment for this customer support chat:\n\n{chat_text}"}
            ],
            max_tokens=150
        )
        result = response.choices[0].message.content.strip()
        print(f"[{time.time():.2f}] Sentiment analysis completed")
        return f"Sentiment Analysis: {result}"
    except Exception as e:
        print(f"[{time.time():.2f}] Sentiment analysis failed: {e}")
        return f"Sentiment analysis failed"

async def analyze_customer_support_chat():
    """Analyze a customer support chat using multiple AI tools concurrently"""
    start = time.time()
    print(f"Started analysis at {start:.2f}")
    
    # Sample customer support chat
    chat_conversation = """
    Customer: Hi, I'm having trouble with my recent order #12345. I ordered a laptop 5 days ago and it still hasn't arrived. I'm really frustrated because I need it for work.
    
    Agent: I'm sorry to hear about the delay with your order. Let me look into this right away. Can you please confirm your email address?
    
    Customer: Yes, it's john.doe@email.com. This is really inconvenient as I have an important presentation tomorrow.
    
    Agent: Thank you for confirming. I can see your order here. It appears there was a shipping delay due to weather conditions in your area. I sincerely apologize for this inconvenience.
    
    Customer: Weather conditions? That wasn't mentioned when I placed the order. What can you do to help me?
    
    Agent: I completely understand your frustration. Here's what I can do: I'll upgrade your shipping to express delivery at no cost, and I'll also provide a 15% discount on your next purchase. Your laptop should arrive by tomorrow morning.
    
    Customer: That's better, but I'm still not happy about the lack of communication. The discount is appreciated though.
    
    Agent: You're absolutely right about the communication issue. I've made a note in your account to ensure you receive proactive updates on all future orders. Is there anything else I can help you with today?
    
    Customer: No, that covers it. Thanks for resolving this quickly once I contacted you.
    
    Agent: You're welcome! Thank you for your patience, and again, I apologize for the inconvenience. Have a great day!
    """
    
    # Run all analysis tools concurrently using asyncio.gather
    results = await asyncio.gather(
        generate_summary(chat_conversation),
        extract_keywords(chat_conversation),
        analyze_sentiment(chat_conversation)
    )
    
    # For comparison, here's how it would look synchronously (commented out):
    # results = []
    # results.append(await generate_summary(chat_conversation))
    # results.append(await extract_keywords(chat_conversation))
    # results.append(await analyze_sentiment(chat_conversation))
    
    end = time.time()
    total_time = end - start
    print(f"Finished analysis at {end:.2f}")
    print(f"Total execution time: {total_time:.2f} seconds\n")
    
    print("=== CUSTOMER SUPPORT CHAT ANALYSIS RESULTS ===\n")
    
    for i, result in enumerate(results, 1):
        print(f"{i}. {result}\n")
        print("-" * 60)

async def analyze_multiple_chats():
    """Demonstrate analyzing multiple customer support chats concurrently"""
    print("\n=== ANALYZING MULTIPLE CHATS CONCURRENTLY ===\n")
    
    start = time.time()
    
    # Sample chats for concurrent analysis
    chat1 = "Customer: My account is locked and I can't log in. Agent: I'll help you reset it right away. Customer: Thanks, that worked perfectly!"
    
    chat2 = "Customer: I want to cancel my subscription immediately! This service is terrible! Agent: I'm sorry to hear that. Let me process your cancellation. Customer: Finally, someone who listens."
    
    chat3 = "Customer: Can you help me upgrade my plan? Agent: Absolutely! What features are you looking for? Customer: Perfect, you've been very helpful!"
    
    # Analyze all chats concurrently
    chat_tasks = [
        asyncio.gather(
            generate_summary(chat1),
            analyze_sentiment(chat1),
            extract_keywords(chat1)
        ),
        asyncio.gather(
            generate_summary(chat2),
            analyze_sentiment(chat2),
            extract_keywords(chat2)
        ),
        asyncio.gather(
            generate_summary(chat3),
            analyze_sentiment(chat3),
            extract_keywords(chat3)
        )
    ]
    
    all_results = await asyncio.gather(*chat_tasks)
    
    end = time.time()
    print(f"Analyzed {len(chat_tasks)} chats in {end - start:.2f} seconds\n")

    for i, (summary, sentiment, keywords) in enumerate(all_results, 1):
        print(f"CHAT {i} ANALYSIS:")
        print(f"  {summary}")
        print(f"  {sentiment}")
        print(f"  Keywords: {', '.join(keywords)}")
        print()

# Main execution
if __name__ == "__main__":
    print("=== Customer Support Chat Analysis with AsyncIO ===\n")
    # asyncio.run(analyze_customer_support_chat())
    asyncio.run(analyze_multiple_chats())
