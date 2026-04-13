import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

# Load the environment variables from the .env file
load_dotenv()


# Initialize the Groq Llama 3 model via LangChain
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

def classify_intent(transcribed_text):
    """Uses Groq Llama 3 to classify the user's intent."""
    print(f"Analyzing intent for: '{transcribed_text}'...")

    prompt_template = """
    You are a strict text classification AI. Classify the user's input into exactly ONE of the following categories:
    - Create a file
    - Write code
    - Summarize text
    - General Chat

    User Input: "{text}"
    
    Return ONLY the exact category name from the list above. Do not add any extra text.
    """
    
    prompt = PromptTemplate(input_variables=["text"], template=prompt_template)
    chain = prompt | llm
    
    try:
        response = chain.invoke({"text": transcribed_text})
        intent = response.content.strip()
        
        # Validation fallback
        valid_intents = ["Create a file", "Write code", "Summarize text", "General Chat"]
        for valid in valid_intents:
            if valid.lower() in intent.lower():
                return valid
        return "General Chat"
            
    except Exception as e:
        return f"Error classifying intent: {str(e)}"