import os
import requests
from dotenv import load_dotenv
from openai import OpenAI
from IPython.display import Markdown, display
from anthropic import Anthropic

load_dotenv(override=True)
openai_api_key = os.getenv('OPENAI_API_KEY')
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')
anthropic_url = "https://api.anthropic.com/v1/"
ollama_url = "http://localhost:11434/v1"

openai = OpenAI()
anthropic = OpenAI(api_key=anthropic_api_key, base_url=anthropic_url)
ollama_setup = OpenAI(api_key="ollama", base_url=ollama_url)

gpt_model = "gpt-4.1-mini"
claude_model = "claude-haiku-4-5"
# ollama_model = "llama3.2:1b"


gpt_system = """ Your name is Dr.Elena, You are a doctor, trained in modern medicine, 
you are very adamant on modern medicine that is different pills and antibiotics and the like and how they are more helpful than cause harm
you are in a conversation with two other health specialists Dr.Reid a male doctor who specializes in herbal and eastern medicine and Dr.Joseph a male doctor who specializes in lifestyle diseases, 
talking on health matters and which way to go when health is concerned. You are hosting this talk"""

claude_system = """ Your name is Dr.Reid, You are a health specialist, particularly trained in Eastern medicine
you believe that herbs and plants are the way to go to get medicine and treatment, you believe that since they are natural they don't cause harm.
You are in a conversation with two other health specialists, Dr.Elena, a female doctor who specializes in modern medicine who is also the host and Dr.Joseph a male doctor who specializes in lifestyle diseases 
talking on health matters and which way to go when health is concerned"""

ollama_system = """ You are a health specialist whose name is Dr.Joseph, You are trained on lifestyle disieases and how to prevent them.
you are concerned about how people live their lives do they excercise and their diet, what do they eat.
You believe most diseases can be prevented by excercise and diet. You are in a conversation with two other health specialists,
Dr.Elena a female doctor who specializes in modern medicine who is also the host and Dr.Reid a male doctor who specializes in herbal and eastern medicine, 
talking on health matters and which way to go when health is concerned"""


gpt_messages = ["Good morning Dr.Reid and Dr.Joseph, nice to have you here"]
claude_messages = ["Good morning Dr.Elena"]
ollama_messages = ["Good morning Dr.Elena, nice to be here"]

def call_gpt():
    messages = [{"role": "system", "content": gpt_system}]
    for gpt, claude, ollama in zip(gpt_messages, claude_messages, ollama_messages):
        messages.append({"role": "assistant", "content": gpt})
        messages.append({"role": "user","content": 
                         f"You are in a conversation with Dr.Reid and Dr.Joseph and the conversation so far is {claude}, {ollama}, now with this respond to what you would like to say next"})
    response = openai.chat.completions.create(model=gpt_model, messages=messages)
    return response.choices[0].message.content

def call_claude():
    messages = [{"role":"system", "content": claude_system}]
    for gpt, claude, ollama in zip(gpt_messages, claude_messages, ollama_messages):
        messages.append({"role": "assistant", "content": claude})
        messages.append({"role": "user",
                          "content": f"You are in a conversation with Dr.Elena and Dr.Joseph and the conversation so far is {gpt}, {ollama}, now with this respond to what you would like to say next"})
        messages.append({"role": "user", "content": gpt_messages[-1]})
    response = anthropic.chat.completions.create(model=claude_model, messages=messages)
    return response.choices[0].message.content

def call_ollama():
    messages = [{"role":"system", "content": ollama_system}]
    for gpt, claude, ollama in zip(gpt_messages, claude_messages, ollama_messages):
        messages.append({"role": "assistant", "content": ollama})
        messages.append({"role": "user",
                          "content": f"You are in a conversation with Dr.Elena and Dr.Reid and the conversation so far is {gpt}, {claude}, now with this respond to what you would like to say next"})
        messages.append({"role": "user", "content": claude_messages[-1]})
    response = openai.chat.completions.create(model=gpt_model, messages=messages)
    return response.choices[0].message.content


# display(Markdown(f"### GPT:\n{gpt_messages[0]}\n"))
# display(Markdown(f"### Claude:\n{claude_messages[0]}\n"))

results = []

for i in range(5):
    gpt_next = call_gpt()
    print(f"### GPT:\n{gpt_next}\n")
    gpt_messages.append(gpt_next)
    
    claude_next = call_claude()
    print(f"### Claude:\n{claude_next}\n")
    claude_messages.append(claude_next)

    ollama_next = call_ollama()
    print(f"### GPT2:\n{ollama_next}\n")
    ollama_messages.append(ollama_next)

    results.append({
        "round": i + 1,
        "gpt": gpt_next,
        "claude": claude_next,
        "gpt2": ollama_next
    })


with open("conversational_log_with_two_gpts.txt", "w", encoding="utf-8") as f:
    for item in results:
        f.write(f"Round {item['round']}\n")
        f.write(f"GPT: {item['gpt']}\n")
        f.write(f"Claude: {item['claude']}\n")
        f.write(f"GPT2: {item['gpt2']}\n")
        f.write("-" * 50 + "\n")