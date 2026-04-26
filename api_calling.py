from google import genai
from dotenv import load_dotenv
import streamlit as st
import os
import io
from gtts import gTTS

load_dotenv()


my_api_key = os.getenv("GEMINI_API_KEY")


client = genai.Client(api_key= my_api_key)

#note generator
def note_generator(img):
    prompt = "Summarize the note of picture format in 100 words. Make sure to add necessary markdown in different sections"

    response = client.models.generate_content(
        model= 'gemini-3-flash-preview',
        contents= [img,prompt]
    )
    return response.text

# audio transcriptor
def audio_transcriptor(text):
    speech = gTTS(text=text,lang = 'en', slow = False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

# quiz generator
def quiz_generator(img,difficulty):
    prompt = f'Generate 3 quizzes based on the {difficulty}. also add different markdown for different section. add correct answers too after the quiz'

    response = client.models.generate_content(
        model= 'gemini-3-flash-preview',
        contents= [img,prompt]
    )

    return response.text


