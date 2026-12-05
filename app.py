import os
import gradio as gr
from google import genai
from google.genai import types
from google.colab import userdata

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
personalities = {
    "tutor":"You are a helpful personal assistant."
}
def study_assistant(question,personality="tutor"):
   system_prompt = personalities[personality]
   response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question
   )
   return response.text

demo = gr.Interface(
    fn=study_assistant,
    inputs=[
        gr.Textbox(lines=4,placeholder="Ask a question...",label="Question"),
        gr.Radio(choices=list(personalities.keys()),value="Friendly",label="Personality")
    ],
    #theme=gr.themes.Glass(),#Glass(),Monochrome(),Ocean(),Citrus(),Base()
    outputs=gr.Textbox(lines=10,label="Response"),
    title="Study Assistant",
    description="Ask a question and get an answer from yout AI study assistant"

)
demo.launch(server_name="0.0.0.0",server_port=int(os.getenv("PORT",7860)))
