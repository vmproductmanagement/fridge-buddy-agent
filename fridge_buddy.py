import os
from google import genai
from google.genai import types

# 1. Initialize the Gemini Client
# The Agents CLI uses the environment variables we set earlier
client = genai.Client()

def analyze_fridge(ingredients: str):
    print(f"🔄 Fridge-Buddy is parsing ingredients: {ingredients}...\n")
    
    # 2. System instructions to enforce the "Human-in-the-Loop" concept
    system_instruction = """
    You are Fridge-Buddy, a zero-waste kitchen concierge. 
    Look at the user's ingredients and suggest a simple recipe. 
    CRITICAL CONSTRAINT: If the recipe absolutely requires a basic kitchen staple 
    (like milk, eggs, or butter) that the user DID NOT list, you must explicitly 
    stop and ask the user if they have it before giving the full recipe steps.
    """
    
    # 3. Call the Gemini model
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"Here is what I have in my fridge: {ingredients}",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.3,
        )
    )
    
    print("🍳 [Fridge-Buddy Autonomous Recipe Suggestion]:")
    print(response.text)

if __name__ == "__main__":
    # Test sample simulating expiring ingredients
    sample_ingredients = "Two brown bananas, leftover white rice, half an onion."
    analyze_fridge(sample_ingredients)
