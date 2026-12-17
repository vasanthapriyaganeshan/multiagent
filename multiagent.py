
import ollama
import requests
import random
import string
import re
from datetime import datetime


# 1. CALCULATOR
def calculator(expression):
    try:
        allowed = "0123456789+-*/().% "

        if not all(c in allowed for c in expression):
            return "Invalid expression"

        return eval(expression)

    except Exception:
        return "Invalid calculation"


# 2. WEATHER
def weather(city):
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=10)
        return response.text

    except Exception:
        return "Weather unavailable"


# 3. SEARCH
def search(query):

    database = {
        "python": "Python is a programming language.",
        "ollama": "Ollama runs LLMs locally.",
        "agent": "AI agents use tools and memory.",
        "rag": "RAG means Retrieval Augmented Generation.",

        
        )
    }

    query = query.lower()

    # Sound love story
    if "sound" in query or "love story" in query:
        return database["sound"]

    # Other database searches
    for key, value in database.items():
        if key in query:
            return value

    return "No result found"


# 4. STUDENT MARKS
def student_marks(name):

    students = {
        "rahul": 85,
        "john": 90,
        "david": 75,
        "priya": 95
    }

    return students.get(name.lower(), "Student not found")


# 5. TEXT ANALYZER
def text_analyzer(text):

    words = len(text.split())
    characters = len(text)

    return f"Words: {words}, Characters: {characters}"


# 6. UNIT CONVERTER
def unit_converter(value, unit):

    conversions = {
        "km": value * 1000,
        "cm": value / 100,
        "mm": value / 1000
    }

    return conversions.get(unit, "Unsupported unit")


# 7. DATE AND TIME
def date_time():

    return datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )


# 8. PASSWORD GENERATOR
def password():

    chars = (
        string.ascii_letters
        + string.digits
        + "!@#$%"
    )

    return ''.join(
        random.SystemRandom().choices(chars, k=12)
    )


# MAIN AI AGENT
def agent(user_input):

    prompt = f"""
    You are an intelligent AI agent.

    Select one tool based on the user request.

    Available tools:
    calculator
    weather
    search
    student_marks
    text_analyzer
    unit_converter
    date_time
    password

    Rules:
    1. Return ONLY tool_name:parameter.
    2. Do not give explanations.
    3. For Sound's love story, always return search:sound.
    4. For Python information, return search:python.
    5. For Ollama information, return search:ollama.
    6. For RAG information, return search:rag.
    7. For general AI agent information, return search:agent.

    Examples:

    calculator:10+20
    weather:Bangalore
    search:python
    search:sound
    student_marks:rahul
    text_analyzer:Python is easy
    unit_converter:5 km
    date_time:
    password:

    User: {user_input}
    """

    response = ollama.chat(
        model="llama3.2:latest",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    decision = response["message"]["content"].strip()

    print("LLM Decision:", decision)

    tool, _, parameter = decision.partition(":")

    tool = tool.strip().lower()
    parameter = parameter.strip()

    # TOOL EXECUTION

    if tool == "calculator":

        result = calculator(parameter)

    elif tool == "weather":

        result = weather(parameter)

    elif tool == "search":

        result = search(parameter)

    elif tool == "student_marks":

        result = student_marks(parameter)

    elif tool == "text_analyzer":

        result = text_analyzer(parameter)

    elif tool == "unit_converter":

        parts = parameter.split()

        if len(parts) != 2:
            return "Example: 5 km"

        try:
            result = unit_converter(
                float(parts[0]),
                parts[1].lower()
            )
        except ValueError:
            result = "Invalid number"

    elif tool == "date_time":

        result = date_time()

    elif tool == "password":

        result = password()

    else:

        result = "No valid tool selected"

    return result


# RUN AI AGENT
while True:

    user = input("\nYou: ")

    if user.lower() == "exit":
        print("Agent: Goodbye!")
        break

    print("Agent:", agent(user))
