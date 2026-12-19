
import json
from urllib import response
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI()


def summarize_text(text):

    # Define expected JSON structure
    json_schema = {
        "type": "object", # The response must be a JSON object.
        "properties": { # Defines the fields that the response can contain.
            "summary": {
                 "type": "string" #The summary field must contain a string.
            },
            "key_points": {
                "type": "array", #The key_points field must contain an array
                "items": {
                    "type": "string" #Every item inside the array must be a string.
                }
            }
        },
        "required": ["summary", "key_points"], #Both summary and key_points must be present.
        "additionalProperties": False #The response cannot contain additional fields beyond those defined 
                                      # in properties.
        #if True: 
        #The LLM may generate additional fields based on:
        # 1. Your system prompt and user prompt.
        # 2. The context and information provided.
        # 3. The model's interpretation of what additional information is useful.

    }

    # Call OpenAI API
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Summarize the given text and extract "
                    "its important key points."
                )
            },
            {
                "role": "user",
                "content": text
            }
        ],
        #- response_format : Tells the OpenAI API that it must generate a response 
        # following that JSON Schema.
        response_format={ 
            "type": "json_schema",
            "json_schema": {
                "name": "text_summary",
                "strict": True, #tells the OpenAI API to enforce the JSON Schema strictly.
                "schema": json_schema 
            }
        }

        # In case of  additionalProperties": True
        # response_format={
        #         "type": "json_object"
        # }
    )

    # Here we are Performing two operations
        # 1.Extract the LLM response
        # 2. Parse the JSON string into a Python dictionary using json.loads().
        # before json.loads() 
        # '{"summary": "AI is growing", "key_points": ["Coding", "Debugging"]}'
        # after json.loads()
            #    {
            #  "summary": "AI is growing",
            #  "key_points": ["Coding", "Debugging"]
            # }
    # All this things needs to be done  manually because we are using the 
    # OpenAI SDK directly without LangChain.
    result = json.loads(response.choices[0].message.content)

    return result
