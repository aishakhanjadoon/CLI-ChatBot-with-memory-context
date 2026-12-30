from pathlib import Path
from typing import Dict, List, Optional
import json

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def client_obj(is_ollama:bool = True)-> OpenAI:
    if is_ollama:
        client = OpenAI(base_url="http://localhost:11434/v1", api_key= "ollama")
    else:
        client = OpenAI()
    return client

def initialize_conversation()->List[Dict[str,str]]:
    return [
        {
            "role":"system",
            "content":"You are a Senior Software Engineer. Guide the juniors by answering their queries"
        }
    ]

def chat(user_input:str, client: OpenAI, model_name: str, message: List[Dict[str,str]])-> str:
    
    
    messages_to_send = message + [{"role": "user", "content": user_input}]
    
    try:
    
        response = client.chat.completions.create(model=model_name, messages=messages_to_send ) # type: ignore
        resp : Optional[str] =response.choices[0].message.content
        if not resp:
            return f"Model returned an empty response"
        message.append({'role':'user', 'content':user_input})
        message.append({'role':'assistant','content': resp})
        return resp
    
    except Exception as e:
        return f"Error with the API: {e}"

def summarize_history(messages: List[Dict[str,str]]) -> List[Dict[str,str]]:
    
    if  len(messages) <=6 :
        return messages
    
    system_prompt = messages[:1]
    for_summary = messages[1:-5]
    newer_messages = messages[-5:]
    
    summary = "Summary of Previous Chats: "+" ".join(
        [m['content'][:50]+"..." for m in for_summary]
    )
    
    return  system_prompt + [{'role':'assistant','content': summary}]+ newer_messages

def save_convo(messages: List[Dict[str,str]],filename:str, encoding="utf-8"):
    with Path(filename).open('w', encoding=encoding) as f:
        json.dump(messages, f, indent=2)

def load_convo(filename:str, encoding="utf-8") -> List[Dict[str,str]]:
    
    try:
    
        with Path(filename).open('r', encoding=encoding) as f:
            return json.load(f)
    except Exception as e:
        print(f"Initializing new conversation: {e}")
        return initialize_conversation()
    
    
def main():
    print("============= Choose your client: =============")
    print("================ 1. OpenAI ====================")
    print("================ 2. Ollama ====================")
    choice = input("1-2: ").strip()
    if choice == '2':
        is_ollama = True
        model_name = "phi4-mini:latest"
    else:
        is_ollama = False
        model_name = "gpt-4o-mini"
        
    client = client_obj(is_ollama=is_ollama)
    message = initialize_conversation()
    
    print("============ Commands Available:=============== ")
    print("=========save, load, summarize, quit ==========")
    while True:
        
        user_input = input("You: ").strip()
        if not user_input:
            continue
        cmd = user_input.lower()
        if cmd == "quit":
            break
        
        elif cmd == "save":
            save_convo(message, "conversation.json")
            print("============ Conversation   Saved ==============")
            continue
        elif cmd == "load":
            message = load_convo("conversation.json")
            print("=========== Conversation   Loaded ==============")
            continue
        elif cmd == "summarize":
            message = summarize_history(message)
            print("========== Summarized  successfully ============")
            continue
            
        response = chat(user_input=user_input,client= client, model_name=model_name, message=message )
        print(f"ASSISTANT: {response}")
        
        if len(message) > 10:
            message = summarize_history(messages=message)
            print("========Previous chat history summarized========")


if __name__ == "__main__":
    main()
        
