import os

import requests

API_URL = "https://ollama.com/api/chat"
HEADERS = {"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]}

def agent(messages):
    payload = {
        "model": "gpt-oss:120b",
        "messages": messages,
        "stream": False,
    }
    response = requests.post(
        API_URL,
        headers=HEADERS,
        json=payload,
        timeout=300,
    )
    response.raise_for_status()
    data = response.json()
    return data["message"]["content"]

messages = [{"role": "user", "content": "Who are you?"}]
print(agent(messages))

#read_file (one file at a time)
#list_files (lists all files in current folder)

messages = {
    {"role"}
}


tool_call_response = True
while tool_call_response:
    new_message = agent(messages)
    messages.append(new_message)
if new_message ["role"] != "tool":
    tool_call_response = False
if new_message ["role" == "tool"]:
    if new_message ["tool_call"] == "list_files":
        filepaths = os.listdir (".")
        tool_message = {
            "role" : "tool",
            "content" : f"Tool name: list_files. output: {file_paths}"
        }
        messages.append(tool_message)

    if new_message["tool_call"] == "read_file":
        tool_arguments = new_message["tool_arguments"]
        file_path = tool_arguments["file_path"]
        with open (file_path, "r") as file:
            file_contents = file.read()
        tool_message = {
            "role" : "tool",
            "content" : f"read_file ({file_path}) tool called, contents: {fil,}"
        }
        messages.append(tool_message)

print(messages[-1])