import os; from config import GEMINI_API_KEY; from google import genai; import time; from google.genai import types

def generate_response(prompt, temperature=0.5):
    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        contents = types.Content(role="user", parts = [types.Part.from_text(text = prompt)])
        generate_content_config=types.GenerateContentConfig(temperature=temperature,response_mime_type="text/plain")
        response = client.models.generate_content(model="gemini-2.0-flash", contents=contents,config=generate_content_config)
        return response.text
    except Exception as e:
        return f'Error generating response: {e}'
    
def temperature_prompt_activity():
    print("="*80)
    print("Advance Prompt Engineering")
    print("="*80)

    print("-"*40)
    print("part1 : Temperature Exploration")
    print("-"*40)

    base_prompt = input("enter a creative prompt ex: write a short story.")
    print("generating response with low temperature of 0.1")
    low_temp_response = generate_response(base_prompt, temperature=0.1)
    print(low_temp_response)

    time.sleep(1)

    print("-"*40)
    print("Medium Temperature (0.5)")
    print("-"*40)

    medium_temp_response = generate_response(base_prompt, temperature=0.5)
    print(medium_temp_response)

    time.sleep(1)

    print("-"*40)
    print("High Temperature (0.9)")
    print("-"*40)

    high_temp_response = generate_response(base_prompt, temperature=0.9)
    print(high_temp_response)

    print("="*80)
    print("Instruction Based Prompt")
    print("="*80)

    topic = input("choose the topic ex: climate change, deep sea exploration, etc.")
    instruction = [
        f"summarize the key facts about {topic} in 3-4 sentences", 
        f"Explain {topic} as if I am a young child.",
        f"Write the pros and cons about {topic}",
        f"Create a piece of fictional news from the year 2050 about {topic}" ]
    for i, instruction in enumerate(instruction,1):
        print(i, ":instruction", instruction)
        response = generate_response(instruction, temperature=0.7)
        print(response)
    time.sleep(1)

    print("="*80)
    print("part3 create your own instruction based prompt")
    print("="*80)
    
    print("\nNow it's your turn! Create an instruction-based prompt and test it with different temperatures.")

    custom_instruction = input("Now it is your turn to customize your own instructions")
    
    custom_temp = float(input("\nSet a temperature (0.1 to 1.0): "))
    try:
        if custom_temp < 0.1 or custom_temp > 1.0:
           print("Invalid temperature. Using default 0.7.")
        custom_temp = 0.7
    except ValueError:
        print("Invalid input. Using default temperature 0.7.")
        custom_temp = 0.7

        print(f"YOUR CUSTOM PROMPT WITH TEMPERATURE {custom_temp}")
    custom_response = generate_response(custom_instruction,temperature=custom_temp)
    print(custom_response)

if __name__ == "__main__":
    temperature_prompt_activity()