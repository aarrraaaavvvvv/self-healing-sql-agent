import os
import agentlightning as agl
from openai import OpenAI
from dotenv import load_dotenv
from database import execute_sql

load_dotenv()
client = OpenAI()

# --- THE REWARD FUNCTION ---
def sql_reward_function(generated_sql, expected_value):
    # Reward Logic:
    # - 0.0 if SQL crashes (Syntax Error)
    # - 0.0 if SQL runs but gives wrong number (Logic Error)
    # - 1.0 if SQL runs AND returns correct value

    # Clean up markdown if LLM adds it
    clean_sql = generated_sql.replace("```sql", "").replace("```", "").strip()
    
    result_df, error = execute_sql(clean_sql)
    
    # 1. Did it crash?
    if error:
        return 0.0  # Punishment for syntax errors
        
    # 2. Did it return data?
    if result_df is None or result_df.empty:
        return 0.0
        
    # 3. Is the answer correct? (Comparing the first cell value)
    try:
        # We compare loosely (string to string) to be forgiving on types
        actual_val = str(result_df.iloc[0,0])
        target_val = str(expected_value)
        
        if actual_val == target_val:
            return 1.0
    except:
        pass
        
    return 0.0

# --- THE AGENT ---
@agl.rollout
def sql_agent(task, prompt_template):
    # task: {'question': '...', 'schema_context': '...', 'expected_answer': '...'}
    
    # Inject Schema info into the prompt
    full_prompt = prompt_template.format(schema=task['schema_context'])
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": full_prompt},
            {"role": "user", "content": task['question']}
        ]
    )
    
    sql_query = response.choices[0].message.content
    
    # Calculate Reward
    score = sql_reward_function(sql_query, task['expected_answer'])
    
    return score
