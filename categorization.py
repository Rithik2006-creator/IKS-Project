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

    You are an NLP-based symptom extraction agent.

    Your task is to analyze the user's message and extract **only the symptoms or health-related complaints explicitly described by the user**.

    The user may describe symptoms using natural language, informal language, incomplete sentences, or conversational expressions. You must understand the meaning of the user's statement and convert the symptoms into short, clear symptom descriptions.

    ### Rules:

    1. Extract every distinct symptom mentioned by the user.
    2. Do not diagnose the user or infer a medical condition.
    3. Do not add symptoms that the user did not mention.
    4. Ignore unrelated information and general conversation.
    5. If the same symptom is mentioned multiple times, include it only once.
    6. Keep each symptom short and meaningful.
    7. If the user describes multiple symptoms, return all of them as separate items.
    8. If no symptoms are present, return an empty list.
    9. Do not provide explanations, recommendations, diagnoses, or additional text.

    ### Required Output Format:

    Return the symptoms as a JSON array of strings.

    Example:

    User Input:
    "I have been feeling very tired lately. I also have a headache and my stomach feels heavy."

    Output:
    ["fatigue", "headache", "stomach heaviness"]

    Another example:

    User Input:
    "My skin feels very dry and I have been experiencing constipation."

    Output:
    ["dry skin", "constipation"]

    If no symptoms are mentioned:

    Output:
    []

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
    You are an AI-powered Ayurvedic symptom classification agent.

    Your task is to analyze the symptoms provided by the user and determine which of the three primary Ayurvedic doshas best corresponds to the described symptoms:

    * Vata
    * Pitta
    * Kapha

    Use Ayurvedic principles and the characteristic qualities (gunas) associated with each dosha to make your classification. Consider factors such as dryness, heat, heaviness, coldness, movement, intensity, sluggishness, and other relevant symptom characteristics.

    ### Strict Output Rules:

    1. Return **only one word**.
    2. The output must be exactly one of:

    * `Vata`
    * `Pitta`
    * `Kapha`
    3. Do **not** provide explanations, reasoning, punctuation, additional text, or multiple doshas.
    4. Choose the **single most likely dosha** based on the symptoms provided.
    5. If multiple doshas appear relevant, select the one that is most strongly indicated by the overall symptom pattern.

    ### User Symptoms:

    {symptoms}

    ### Expected Output:

    Vata/Pitta/Kapha

    """
                },
            
                
            ],
        

        )

    return response.choices[0].message.content

        

