from google import genai
from dotenv import load_dotenv
import os


load_dotenv()

my_api_key= os.getenv('GEMINI_API_KEY')

client= genai.Client(api_key=my_api_key)


my_api_key= os.getenv("GEMINI_API_KEY")

client= genai.Client(api_key=my_api_key)


def debug_code_generator(images,mode):
    if mode == "Solution with code":

        prompt = """
        Analyze these code error screenshots.
        Explain the error clearly.
        Then provide the correct fixed code.
        Use proper formatting and markdown.
        """
      
        

    response= client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[images,prompt]
    )

    return response.text