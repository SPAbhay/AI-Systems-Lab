import os
import sqlite3
from ollama import chat
from ollama import ChatResponse

def run_query(sql):
    """Executes SQL against our local DB"""
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()
    
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        return results
    except Exception as e:
        return f"Error: {e}"
    finally:
        conn.close()
        
def shallow_text_to_sql(user_query):
    print(f"User asks: '{user_query}'")
    
    # Direct prompt, no context, no safety
    system_prompt = """
    You are a SQL expert. 
    Table 'users': id, name, state, signup_date. 
    Table 'orders': id, user_id, amount, date.
    Return ONLY the SQL query. Nothing else.
    """
    
    response: ChatResponse = chat(
        model="gemma3", 
        messages=[
            {"role": "system", "content": system_prompt}, 
            {"role": "user", "content": user_query}
        ]
    )
    
    # Extract SQL safety
    sql = (
        response.message.content
        .replace("```sql", "")
        .replace("```", "")
        .strip()
    )
    
    print(f"Generate SQL: {sql}")
    
    # Run SQL
    result = run_query(sql)
    print(f"Result: {result}")
    
if __name__ == "__main__":
    print("The Stateless shallow approach")
    
    shallow_text_to_sql("How many users are in CA?")
    
    shallow_text_to_sql("What about TX?")
          