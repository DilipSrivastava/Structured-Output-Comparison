
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import json

load_dotenv()

llm = ChatOpenAI(model="gpt-5.4-mini")


def summarize_text(text):

    json_schema = {
        "type": "object",
        "properties": {
            "summary": {
                "type": "string"
            },
            "key_points": {
                "type": "array",
                "items": {
                    "type": "string"
                }
            }
        },
        "required": ["summary", "key_points"],
        "additionalProperties": True
    }

    structured_llm = llm.with_structured_output(
        method="json_mode"
    )

    prompt = f"""
    Analyze the following text.

    Return a valid JSON object following this structure:
    {json.dumps(json_schema, indent=2)}

    Include these additional fields:
    - category: The subject category
    - sentiment: Overall sentiment
    - importance: High, Medium, or Low

    Text:
    {text}
    """

    response = structured_llm.invoke(prompt)

    return response
