import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

# Ensure the output directory exists and get its absolute path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'output'))
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Initialize the LLM for generating code and summaries
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.2)

def safe_write_file(filename, content):
    """
    Strict safety function. Writes content to a file ONLY within the output/ folder.
    Prevents path traversal attacks (e.g., trying to save to "../../windows/system32").
    """
    filepath = os.path.abspath(os.path.join(OUTPUT_DIR, filename))
    
    # SECURITY CHECK: Make sure the final path still starts with the output directory path
    if not filepath.startswith(OUTPUT_DIR):
        return "Security Error: Blocked attempt to write outside the output directory."
        
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Success: Created '{filename}' in the output folder."
    except Exception as e:
        return f"Error writing file: {str(e)}"


def execute_write_code(user_text):
    """Generates code based on user prompt and saves it."""
    # 1. Ask the LLM to generate the code
    code_prompt = PromptTemplate(
        input_variables=["text"],
        template="Write the code for the following request: '{text}'. Return ONLY the raw code, no markdown formatting, no explanations."
    )
    code = (code_prompt | llm).invoke({"text": user_text}).content.strip()
    
    # Clean up markdown if the LLM still includes it
    if code.startswith("```"):
        code = "\n".join(code.split("\n")[1:-1])

    # 2. Ask the LLM to suggest a filename
    name_prompt = PromptTemplate(
        input_variables=["text"],
        template="Based on this request: '{text}', suggest a simple filename with the correct extension (e.g., script.py, index.html). Return ONLY the filename."
    )
    filename = (name_prompt | llm).invoke({"text": user_text}).content.strip()

    # 3. Save it securely
    return safe_write_file(filename, code)


def execute_summarize(user_text):
    """Summarizes text and saves it to a summary file."""
    summary_prompt = PromptTemplate(
        input_variables=["text"],
        template="Summarize the core points of the following text in a concise manner: '{text}'"
    )
    summary = (summary_prompt | llm).invoke({"text": user_text}).content.strip()
    
    return safe_write_file("summary.txt", summary)


def execute_general_chat(user_text):
    """Handles standard conversation."""
    chat_prompt = PromptTemplate(
        input_variables=["text"],
        template="You are a helpful AI assistant. Respond to this: '{text}'"
    )
    response = (chat_prompt | llm).invoke({"text": user_text}).content.strip()
    return f"Agent: {response}"