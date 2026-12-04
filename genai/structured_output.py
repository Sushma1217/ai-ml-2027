import os
from dotenv import load_dotenv
from groq import Groq
import json

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    raise ValueError("api key is missing")

client = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-20b"

REQUEST_SCHEMA = {
    "type": "object",
    "properties": {
        "intent": {
            "type": "string"
        },
        "format": {
            "type": "string",
            "enum": ["PDF", "CSV", "Excel", "None"]
        },
        "requires_confirmation": {
            "type": "boolean"
        }
    },
    "required": [
        "intent",
        "format",
        "requires_confirmation"
    ],
    "additionalProperties": False
}

def extract_request(user_request):
    prompt = f"""
    Analyse the user's request.
    Return a JSON object with these fields:
    - intent: the user's intention
    - format: requested file format
    - requires_confirmation: true or false

    User request: {user_request}
    """
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1,
        max_completion_tokens=200,
        response_format={
    "type": "json_schema",
    "json_schema": {
        "name": "request_analysis",
        "strict": True,
        "schema": REQUEST_SCHEMA
    }
}
    )
    return response.choices[0].message.content

# temperature=0.1 encourages a more consistent response.


result = '{"intent": "download_report", "format": "CSV"}'
result = extract_request(
    "Download my monthly reconciliation report in CSV format"
)
print(result)

# since the rresult will be in json and to access those elements we need json.loads()
data = json.loads(result)

print(data)
print(type(data))

print(data["intent"])
print(data["format"])
print(data["requires_confirmation"])


#Python dictionary into formatted JSON text.
request_data = {
    "intent": "download_report",
    "format": "CSV",
    "requires_confirmation": False
}
json_text = json.dumps(request_data, indent=2)
print(json_text)

# Use JSON mode in the Groq API################
# Update your API call in extract_request() by adding:
# response_format={"type": "json_object"}

###############Validate the returned data############
def validate_request(data):
 required_fields= [ "intent","format","required_confirmation"]
 for field in required_fields:
    if field not in data:
       raise ValueError(f"missing field:{field}")
 if not isinstance(data["requires_confirmation"],bool):
    raise ValueError("requires_confirmation must be a boolean")
 return data


##########Now update your test:###########
result = extract_request(
    "Download my monthly reconciliation report in CSV format"
)
try:
   data = json.loads(result)
   validated_data = validate_request(data)
   print(validated_data["intent"])
   print(validated_data["format"])
except json.JSONDecodeError:
    print("The model returned invalid JSON")
except ValueError as error:
      print("Validation failed:", error)
# json.loads() checks whether the text is valid JSON.
# validate_request() checks whether the parsed data follows the structure your application expects.



####Structured Outputs with JSON Schema###########
# intent must be a string.
# format must be either PDF, CSV or Excel.
# requires_confirmation must be a Boolean.
# No additional fields are allowed.

# Now replace the response_format in your API call with:
# response_format={
#     "type": "json_schema",
#     "json_schema": {
#         "name": "request_analysis",
#         "strict": True,
#         "schema": REQUEST_SCHEMA
#     }
# }

# One practical coding exercise
requests = [
    "Download my monthly report in CSV format",
    "I need the customer summary as a PDF",
    "Show me the latest reconciliation report"
]
for user_request in requests:
   result = extract_request(user_request)
   data = json.loads(result)
   print(user_request) #throwing error= its displaying as none
   print("Response:", data)