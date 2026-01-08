import agentlightning as agl
from openai import AsyncOpenAI
from agent import sql_agent
from database import setup_database
import os
from dotenv import load_dotenv

load_dotenv()

# Ensure DB exists
setup_database()

# --- TRAINING DATA ---
# Real scenarios where beginners fail (joins, sums, filters)
SCHEMA_INFO = "Tables: users(id, name, country), orders(order_id, user_id, amount, order_date)"

train_data = [
    {
        "question": "How many users are from USA?",
        "schema_context": SCHEMA_INFO,
        "expected_answer": 2
    },
    {
        "question": "What is the total amount of all orders?",
        "schema_context": SCHEMA_INFO,
        "expected_answer": 350.5
    },
    {
        "question": "How many orders did Alice make?",
        "schema_context": SCHEMA_INFO,
        "expected_answer": 2  # Requires joining users and orders or subquery
    },
    {
        "question": "What is the sum of orders for user id 2?",
        "schema_context": SCHEMA_INFO,
        "expected_answer": 200.0
    }
]

def main():
    print("Starting SQL Agent Training...")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found in .env file.")
        return

    optimizer = agl.APO(inference_client=AsyncOpenAI(api_key=api_key))
    
    # Start with a WEAK prompt. The AI will learn to improve it.
    initial_prompt = agl.PromptTemplate(
        "You are a SQL expert. Write a query for the user based on the schema: {schema}"
    )
    
    trainer = agl.Trainer(
        algorithm=optimizer,
        initial_resources={"prompt_template": initial_prompt},
        n_runners=2 
    )
    
    print(f"Starting training loop with {len(train_data)} examples...")
    trainer.fit(
        agent=sql_agent,
        train_dataset=train_data
    )
    
    print("Training Done. The agent has optimized its own instructions.")

if __name__ == "__main__":
    main()
