

import os

import requests

API_URL = "https://ollama.com/api/chat"
HEADERS = {"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]}

def agent(messages):


    system_message = {"role" : "system" ,
                      "content" : "You are a helfpul legal AI assitant, only provide information that is provided to you in the message history"}

    messages.insert(0, system_message)

    file_path = "EDiscovery/02_email_Okafor_to_personal_2024-03-14.txt"
    
    with open(file_path, "r") as file:
        file_contents = file.read()

    file_message = {
        "role" : "user" ,
        "content" : f"Here are the ocntents of a file called {file_path}:\n{file_contents}"} 

    messages.insert(1, file_message)

    file_path2 = "EDiscovery/03_email_Corvane_recruiter_2024-02-02.txt"
    with open(file_path2, "r") as file2:
        file_contents2 = file2.read()

    file_message2 = {
        "role" : "user" ,
        "content" : f"Here are the ocntents of a file called {file_path2}:\n{file_contents2}"} 

    messages.insert(2, file_message2)

    file_path3 = "EDiscovery/06_email_Tidewater_Marina_offsite_2024-05-10.txt"
    with open(file_path3, "r") as file3:
        file_contents3 = file3.read()
    
    file_message3 = {
        "role" : "user" ,
        "content" : f"Here are the ocntents of a file called {file_path3}:\n{file_contents3}"} 
    
    messages.insert(3, file_message3)

    file_path4 = "EDiscovery/08_email_Lindqvist_to_counsel_2024-04-02.txt"
    with open(file_path4, "r") as file4:
        file_contents4 = file4.read()
        
    file_message4 = {
        "role" : "user" ,
        "content" : f"Here are the ocntents of a file called {file_path4}:\n{file_contents4}"} 
        
    messages.insert(4, file_message4)

    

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

question = "Tell me about the foruth file"
messages = [{"role": "user", "content": question}]
print(agent(messages))
