import google.generativeai as genai

# Configure Gemini with API Key
genai.configure(api_key="YOUR_API_KEY")  # Replace with your Gemini 2.5 Pro API key

# Select Gemini 2.5 Pro Model
model = genai.GenerativeModel("gemini-2.5-pro-exp-03-25")

def get_gemini_response(user_message):
    try:
        response = model.generate_content(
            contents=[{"role": "user", "parts": [{"text": user_message}]}]
        )
        return response.candidates[0].content.parts[0].text
    except Exception as e:
        return f"Error: {str(e)}"

# Example: Test with a simple user message
if __name__ == "__main__":
    while True:
        user_message = input("User: ")
        if user_message.lower() in ["exit", "quit"]:
            break
        bot_reply = get_gemini_response(user_message)
        print("INGRES Assistant:", bot_reply)
