from openai import OpenAI

import os
from dotenv import load_dotenv


load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_profile_info(profile_text):
    prompt = f"""
    Extract the following information from the given LinkedIn profile text:
    1. Name
    2. Current Job Title
    3. Current Company
    4. Location
    5. Summary

    Profile Text:
    {profile_text}

    Please provide the extracted information in a structured format.
    """

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
        temperature=0.5,
    )

    print("Response from OpenAI: ", response.choices[0].message.content)
    return response.choices[0].message.content