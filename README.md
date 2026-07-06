# Fridge-Buddy: Anti-Waste Recipe Concierge

A lightweight, local AI agent built during the Kaggle 5-Day AI Agents Intensive. Fridge-Buddy helps users reduce food waste by taking a simple list of ingredients and generating tailored recipes that prioritize expiring food items.

## Course Features Implemented
* **Autonomous Task Planning:** Breaks down raw ingredients into flavor profile nodes using an execution framework.
* **Human-in-the-Loop Triage:** Prompts the user in the terminal dynamically if an essential secondary ingredient (like milk or butter) is missing.
* **Context Engineering:** Utilizes explicit boundary constraints to prevent hallucinating extra, unowned ingredients.

## Local Setup Instructions
1. Clone this repository.
2. Ensure you have `uv` and Node.js installed.
3. Add your Gemini API key to your environment variables:
   `$env:GEMINI_API_KEY="your_api_key_here"`
4. Run the setup and playground:
   `uvx google-agents-cli setup`
   `agents-cli playground`
