
def message_history(messages, content, role):
    # If content is already an Ollama messgae object 
    if hasattr(content, "role"):
        messages.append(content)
    else:
        messages.append({
                    "role": role, 
                    "content": content
    })