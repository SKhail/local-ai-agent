
from tools import unknowntool
from registry import tool_registry
from memory import message_history
from llm_client import send_message

MAX_MESSAGE = 25
messages = [{
                    'role': 'system',
                    'content': 'give me a concise answer to the question asked by the user'
                },
]

def ask_user_input():
    while True:
        user_input = input("Please enter your question: ")
        if user_input.strip() == "":
            print("Input cannot be empty. Please try again.")
        else:
            break
    return user_input

def main():
    MAX_LIMIT = 5
    try:
        while True:
            user_question = ask_user_input()

            if user_question.lower() in ['exit', 'quit']:
                print("Exiting the program.")
                break

            message_history(messages, user_question, "user")
            
            count = 0
            
            while True:
                response = send_message(messages)

                message_history(messages, response.message, "assistant")

                tool_calls = response.message.tool_calls

                #Sucessful completion 
                if not tool_calls:
                    print(response.message.content)
                    break 

                # Safety limit 
                if count >= MAX_LIMIT:
                    print("Error Message: Maximum tool execution limit reached")
                    break

                # Execute requested tools
                for tool_call in tool_calls:
                    function_name = tool_call['function']['name']
                    args = tool_call['function']['arguments']
                    
                    if function_name in tool_registry:
                        try:
                            result = tool_registry[function_name](**args)
                        except TypeError as e:
                            result = f"Invalid or missing arguments: {e}"
                        except Exception as e:
                            result = f"An error occured: {e}"
                    else:
                        result = unknowntool()
                        # send the data to messages
                    messages.append({
                                "role": "tool", 
                                "tool_name": function_name, 
                                "content": str(result) 
                                })
                count += 1
    except Exception as e:
        print(f"an Error Occured: {e}")    





if __name__ == "__main__":
    main()



