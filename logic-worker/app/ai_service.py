import logging
import os
from openai import OpenAI

log = logging.getLogger("ai_service")

class AIService:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_response(self, user_text: str) -> str:
        """Generate AI response using ChatGPT"""
        log.info(f"Generating AI response for user text")

        try:
            # Ensure user_text is not empty
            if not user_text or not user_text.strip():
                return "I received an empty message. Please provide a question or request for me to help with."

            # Create system role and user message
            system_role = "You are a helpful assistant that provides clear, accurate, and useful responses to user questions and requests."
            user_message = f"Please help me with the following: {user_text.strip()}"

            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": system_role},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=500,
                temperature=0.7
            )

            result = response.choices[0].message.content
            log.info(f"AI response generated successfully")
            return result

        except Exception as e:
            log.error(f"Error calling OpenAI API: {e}")
            return f"I'm sorry, I encountered an error while processing your request: {str(e)}"