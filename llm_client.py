from ollama import chat
from tools import multiplication, addition, subtraction, list_available_files, load_files


def send_message(messages):
    response = chat(
        model='qwen3.5:latest',
        messages=messages, 
        think=False, 
        tools=[multiplication, addition, subtraction, list_available_files, load_files])
    
    return response
