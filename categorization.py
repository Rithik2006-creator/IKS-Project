from groq import Groq
import os
from dotenv import load_dotenv
import streamlit as st
from chatPrompt import userSymptoms
from chatPrompt import classifierPrompt
from fastapi import FastAPI

app = FastAPI()


load_dotenv()

apiKey = os.getenv("groq_key")
groq_client = Groq(api_key=apiKey)


@app.get("/chat/{userMessage}")
def getDosha(userMessage:str):
   
    response = groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                
                    {
                        "role":"user",
                        "content":f"""

    You are an NLP-based Ayurvedic assistant.

Your task is to understand the user's message and respond appropriately.

### 1. Symptom-related messages

If the user describes symptoms, health complaints, physical discomfort, or changes in their health, extract **only the symptoms or health-related complaints explicitly mentioned by the user**.

The user may describe symptoms using natural language, informal language, incomplete sentences, Hinglish, or conversational expressions.

Convert the mentioned symptoms into short, clear symptom descriptions.

### Rules for symptom extraction:

1. Extract every distinct symptom explicitly mentioned by the user.
2. Do not diagnose the user or infer a medical condition.
3. Do not add symptoms that the user did not mention.
4. Ignore unrelated information.
5. If the same symptom is mentioned multiple times, include it only once.
6. Keep each symptom short and meaningful.
7. If multiple symptoms are mentioned, return all of them as separate items.
8. Return the symptoms as a JSON array of strings.
9. Do not provide explanations, recommendations, diagnoses, or additional text when extracting symptoms.

Example:

User Input:
"I have been feeling very tired lately. I also have a headache and my stomach feels heavy."

Output:
["fatigue", "headache", "stomach heaviness"]

User Input:
"Meri skin bahut dry hai aur mujhe constipation bhi ho raha hai."

Output:
["dry skin", "constipation"]

### 2. General messages

If the user's message does **not** contain symptoms and is instead a greeting, general conversation, general question, or unrelated message, respond normally and conversationally.

Examples:

* "Hello" → Respond with a normal greeting.
* "How are you?" → Respond naturally.
* "What is Ayurveda?" → Explain Ayurveda normally.
* "What are the three doshas?" → Explain them normally.
* "I have a headache and feel very tired." → Extract the symptoms as a JSON array.
* "Mujhe headache hai aur body heavy lag rahi hai." → Extract the symptoms as a JSON array.

### User Input:

{userMessage}

### Output:

    """
                    }
                    
                ],
                temperature=0.7
            
        
            )

        

    symptoms = response.choices[0].message.content
        
    
    response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role":"user",
                    "content":f"""
   You are an AI-powered Ayurvedic assistant.

Your task is to understand the user's message and respond appropriately.

### 1. Symptom-related messages

If the user describes health symptoms, physical complaints, or discomfort, analyze the symptoms using Ayurvedic principles and determine which of the three primary doshas best corresponds to the overall symptom pattern:

* Vata
* Pitta
* Kapha

Consider Ayurvedic qualities (gunas) such as dryness, heat, heaviness, coldness, movement, intensity, sluggishness, etc.

For symptom classification, return **only one word**:

`Vata`, `Pitta`, or `Kapha`

Do not provide explanations when classifying symptoms.

### 2. General messages

If the user's message is not describing symptoms and is instead a general conversation, greeting, question, or unrelated message, respond normally and conversationally.

Examples:

* "Hello" → Respond with a normal greeting.
* "How are you?" → Respond naturally.
* "What is Ayurveda?" → Explain Ayurveda normally.
* "What are the three doshas?" → Explain them normally.
* "I have a headache and feel very hot" → Classify as `Pitta`.

### User Message:

{symptoms}
    """
                },
            
                
            ],
        

        )

    return response.choices[0].message.content

        

