# import os

# import requests

# API_URL = "https://ollama.com/api/chat"
# HEADERS = {"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]}

# tool_schema = {
#     "type": "function",
#     "function": {
#         "name": "add2",
#         "description": "Use this when the user wants to add two numbers",
#         "parameters": {
#             "type": "object",
#             "properties": {
#                 "arg1": {"type": "string", "description": "the first number to add"},
#                 "arg2": {"type": "string", "description": "the second number to add"}
#             },
#             "required": ["arg1", "arg2"]
#         }
#     }
# }

# def agent(messages):
#     tools = [
#         tool_schema]
#     payload = {
#         "model": "gpt-oss:120b",
#         "messages": messages,
#         "stream": False,
#         "tools": tools
#     }
#     response = requests.post(
#         API_URL,
#         headers=HEADERS,
#         json=payload,
#         timeout=300,
#     )
#     response.raise_for_status()
#     data = response.json()
#     import pprint
#     printer = pprint.pprint
#     printer(data)

#     message = data["message"]
#     tool_calls = message.get("tool_calls", [])

#     printer(tool_calls)

#     if "tool_calls" in message:
#         print("we got a tool call")
#     else:
#         print("womp womp")

#     return data["message"]["content"]

# messages = [{"role": "user", "content": "what is 98 + 257. use the function"}]
# print(agent(messages))

import os

import requests

API_URL = "https://ollama.com/api/chat"
HEADERS = {"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]}

tool_schema = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Use this when the user asks for the weather forcast in a location",
        "parameters": {
            "type": "object",
            "properties": {
                "Location": {"type": "string", "description": "The location of which we want the weather"}
            },
            "required": ["Location"]
        }
    }
}

def agent(messages):
    tools = [
        tool_schema]
    payload = {
        "model": "gpt-oss:120b",
        "messages": messages,
        "stream": False,
        "tools": tools
    }
    response = requests.post(
        API_URL,
        headers=HEADERS,
        json=payload,
        timeout=300,
    )
    response.raise_for_status()
    data = response.json()
    import pprint
    printer = pprint.pprint
    printer(data)

    message = data["message"]

    tool_calls = message.get("tool_calls", [])

    printer(tool_calls)

    if "tool_calls" in message:
        print("we got a tool call")
        tool_calls = message["tool_calls"]
        tool_call = tool_calls[0]
        printer(tool_call)

        function_name = tool_call["function"]["name"]
        function_arguments = tool_calls["function"]["arguments"]
    if function_name == "add2":
        agr1 = int(function_arguments["arg1"])
        agr2 = int(function_arguments["arg2"])
        print(f"function_name: {function_name}")
        print(f"arg1: {arg1}")
        print(f"arg2: {arg2}")

        output = arg1 + arg2
        print(output)

    else:
        print("womp womp")

    return data["message"]["content"]

messages = [{"role": "user", "content": "what is 100 + 23"}]
print(agent(messages))

