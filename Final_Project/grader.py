
import os
import glob

import requests

API_URL = "https://ollama.com/api/chat"
HEADERS = {"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]}

read_file_tool_schema = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Use this when the user wants read a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the file to read"},
            },
            "required": ["path"]
        }
    }
}
list_files_schema = {
    "type": "function",
    "function": {
        "name": "list_files",
        "description": "Use this when the user wants to list files in the current working directory by default, or in a named directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the directory on which to list the files."}
            },
            "required": []
        }
    }
}


write_file_tool_schema = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Use this when the user wants write a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the file to write"},
                "content" : {"type" : "string", "description": "the text to write into the file"}
            },
            "required": ["path"]
        }
    }
}

run_python_schema = {
    "type": "function",
    "function": {
        "name": "run_file",
        "description": "Use this when the user wants run a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the file to run"},
                "content" : {"type" : "string", "description": "the path with filename and extension of the file to run. Only .txt and .py"}
            },
            "required": ["path"]
       }
    }
}
def agent(messages):
    tools = [
        read_file_tool_schema, list_files_schema, write_file_tool_schema, run_python_schema
    ]
    payload = {
        "model": "gpt-oss:20b",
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
    message = data["message"]
    return message
tool_called = True
messages = [
    {"role": "user",
     "content": "You are grading a public defender's case memo. First, read rubric.txt. Second, read answer_key.txt and find the entry for Case_1. Third, read the original article at Data/Articles/Case_1.txt. Fourth, read the memo at Output/Case_1_Memo.txt. Score the memo using only the rubric and the Case_1 answer key entry. Finally, write the score sheet to Scores/Case_1_Score.txt in the format the rubric requires."}
]
while tool_called:
    message = agent(messages)
    print(message)
    tool_called = "tool_calls" in message
    if tool_called:
        print("tool called!")
        tool_calls = message["tool_calls"]
        messages.append(message)
        tool_call = tool_calls[0]
        function_name = tool_call["function"]["name"]
        function_arguments = tool_call["function"]["arguments"]
        if function_name == "list_files":
            path = "."






            if "path" in function_arguments:
                path = function_arguments["path"]
            print(f"arguments for list_files: {path}")
            #files = "\n".join(os.listdir(path))
            files = glob.glob(f"{path}/*")
            output = files
        if function_name == "read_file":
            path = function_arguments["path"]
            with open(path, "r") as file:
                file_content = file.read()
            output = file_content

        if function_name == "write_file":
            path = function_arguments["path"]
            content = function_arguments["content"]

            with open (path, "w") as file:
                file.write(content)

            output = f"file written to {path} with content"
        # if function_name == "add2":
        #     arg1 = int(function_arguments["arg1"])
        #     arg2 = int(function_arguments["arg2"])
        #     print(f"function_name: {function_name}")
        #     print(f"arg1: {arg1}")
        #     print(f"arg2: {arg2}")
        #     output = arg1 + arg2


        tool_message = {
            "role": "tool",
            "content": f"The output of tool {function_name} is: {output}"
        }
        messages.append(tool_message)
    else:
        ai_message = {
            "role": message["role"],
            "content": message["content"]
        }
        messages.append(ai_message)
last_message = messages[-1]
import pprint
printer = pprint.pprint
# printer(last_message)
print
