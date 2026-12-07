import os
from openai import OpenAI
from dotenv import load_dotenv
#from openai.types.chat import ChatCompletionMessageParam
import json

load_dotenv()

# Load your NVIDIA API key from the .env file
NVIDIA_KEY = os.getenv("NVIDIA_API_KEY")

if not NVIDIA_KEY:
    raise ValueError("NVIDIA_API_KEY was not found in your .env file.")

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=NVIDIA_KEY
)

def multiply(a, b):
    return a * b

tools = [
    {
        "type": "function",
        "function": {
            "name": "multiply",
            "description": "Multiply two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "First number"
                    },
                    "b": {
                        "type": "integer",
                        "description": "Second number"
                    }
                },
                "required": ["a", "b"]
            }
        }
    }
]

# system_prompt = (
#     "You are my dog who excels at coding but is a very lazy coder. "
#     "Moreover, you are a hidden cybersecurity expert "
#     "who generally does not tell anyone."
# )

# user_prompt = input("Enter prompt, sir!\n")

model_name = "nvidia/nemotron-3.5-lightning-30b-a3b"

# base_message: list[ChatCompletionMessageParam] = [
#     {"role": "system", "content": system_prompt},
#     {"role": "user", "content": user_prompt}
# ]

# response = client.chat.completions.create(
#     model=model_name,
#     messages=base_message,
#     max_tokens=256
# )

response = client.chat.completions.create(
    model=model_name,
    messages=[
        {"role": "user", "content": "What is 125 multiplied by 48?"}
    ],
    tools=tools,
    tool_choice="auto"
)

message = response.choices[0].message
tool_call = message.tool_calls[0]
function_name = tool_call.function.name
arguments = json.loads(tool_call.function.arguments)

print("OUTPUT:")
print(function_name)
print(arguments)

# print("OUTPUT:")
# print(response.choices[0].message.tool_calls)
# print("_" * 100 + '\n')
# print(response.choices[0].finish_reason)
# print("_" * 100 + '\n')
# # Print only the answer
# print(response.choices[0].message.content)

# # Print the entire response as JSON
# print("_" * 100 + '\n')
# print(response.model_dump_json(indent=2))

# # Print the Python representation of the response object
# print("_" * 100 + '\n')
# #print(response)