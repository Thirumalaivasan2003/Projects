from google.generativeai import GenerativeModel
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from environment variable
api_key = os.environ.get('GOOGLE_API_KEY', 'AIzaSyBRieium-tExuM0bqTQqRVExRjqP4BBzYE')
genai.configure(api_key=api_key)
model = GenerativeModel("gemini-2.5-pro")

def generate_checklist(prompt="Give me a beginner travel checklist in bullet points"):
    """
    Generate a checklist using Google's Gemini AI
    
    Args:
        prompt (str): The prompt to send to the AI model
        
    Returns:
        str: The generated response from the AI model
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating content: {str(e)}"

if __name__ == "__main__":
    # Example usage
    result = generate_checklist()
    print(result)
