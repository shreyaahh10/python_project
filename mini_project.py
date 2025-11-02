# ai_prompt_logger.py

from datetime import datetime

prompt = input("Enter your AI prompt: ")

with open("prompt_history.txt", "a") as f:
    f.write(f"{datetime.now()} - {prompt}\n")

print("Prompt saved!")
