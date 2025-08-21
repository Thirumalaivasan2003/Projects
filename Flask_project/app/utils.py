import google.generativeai as genai

genai.configure(api_key="AIzaSyBRieium-tExuM0bqTQqRVExRjqP4BBzYE")

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_checklist(prompt):
    try:
        response = model.generate_content(f"Create a concise checklist for: {prompt}. Give me 8-10 simple, actionable items without any formatting, bullet points, or markdown. Just plain text items, one per line.")
        raw_output = response.text.strip()
        
        # Clean and process the output
        checklist = []
        for line in raw_output.split("\n"):
            line = line.strip()
            if line:
                # Remove markdown formatting and common prefixes
                clean_line = line.replace('**', '').replace('*', '').replace('-', '').replace('•', '').replace('☐', '').replace('[ ]', '')
                clean_line = clean_line.strip()
                
                # Remove leading numbers and dots
                import re
                clean_line = re.sub(r'^\d+\.?\s*', '', clean_line)
                
                # Only add if the line has meaningful content
                if clean_line and len(clean_line) > 3:
                    checklist.append(clean_line)
        
        return checklist
    except Exception as e:
        print("Gemini Error:", e)
        return ["Something went wrong while generating checklist."]
