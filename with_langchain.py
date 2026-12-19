
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize LangChain model
llm = ChatOpenAI(model="gpt-5.4-mini")


def summarize_text(text):

    # Define expected JSON structure
    json_schema = {
        "title": "TextSummary",
        "description": "Summarize text and extract key points",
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
        "additionalProperties": False
    }

    # Create structured output model
    structured_llm = llm.with_structured_output(json_schema)

    # Invoke the model
    # LangChain internally handles response extraction and parsing, 
    # returning the structured result directly.
    response = structured_llm.invoke(
        f"Summarize the following text and extract its key points:\n\n{text}"
    )

    return response
