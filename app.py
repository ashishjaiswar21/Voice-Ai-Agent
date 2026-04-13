import gradio as gr
from backend.stt import transcribe_audio
from backend.intent_agent import classify_intent
from backend.tools import (
    execute_write_code, 
    execute_summarize, 
    execute_general_chat, 
    safe_write_file
)

def process_voice_command(audio_filepath):
    """The main pipeline: Audio -> Text -> Intent -> Action"""
    if not audio_filepath:
        return "No audio provided.", "None", "No action taken."

    # 1. Speech-to-Text
    transcription = transcribe_audio(audio_filepath)
    if transcription.startswith("Error"):
        return transcription, "Error", "Pipeline halted due to STT error."

    # 2. Intent Understanding
    intent = classify_intent(transcription)

    # 3. Tool Execution
    result = ""
    if intent == "Write code":
        result = execute_write_code(transcription)
    elif intent == "Create a file":
        # For a simple file creation request, we create a default text file
        result = safe_write_file("new_document.txt", f"Created by Voice AI Agent based on prompt: '{transcription}'")
    elif intent == "Summarize text":
        result = execute_summarize(transcription)
    else:
        # Fallback to General Chat
        result = execute_general_chat(transcription)

    # Return the three outputs required by the assignment UI
    return transcription, intent, result


# --- Gradio User Interface ---
with gr.Blocks(title="Voice AI Agent") as demo:
    gr.Markdown("# 🎙️ Voice-Controlled AI Agent")
    gr.Markdown("Speak a command to create files, write code, or summarize text. All files are safely generated in the `output/` directory.")

    with gr.Row():
        # Left Column: Inputs
        with gr.Column(scale=1):
            audio_input = gr.Audio(type="filepath", label="Voice Command (Mic or Upload)")
            submit_btn = gr.Button("Execute Command", variant="primary")

        # Right Column: Pipeline Outputs
        with gr.Column(scale=1):
            transcription_out = gr.Textbox(label="1. Transcribed Text", interactive=False)
            intent_out = gr.Textbox(label="2. Detected Intent", interactive=False)
            result_out = gr.Textbox(label="3. System Action & Result", interactive=False, lines=4)

    # Connect the button to the backend pipeline
    submit_btn.click(
        fn=process_voice_command,
        inputs=audio_input,
        outputs=[transcription_out, intent_out, result_out]
    )

if __name__ == "__main__":
    # Launch the web application
    demo.launch()