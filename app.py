import gradio as gr
from assistant import chat

DESCRIPTION = """
# 🤖 AI-Powered HR Assistant

Ask me anything HR-related! I can help you with:
- 👤 **Employee details** — *"Get details for employee E12345"*
- 📅 **Leave balances** — *"What is my leave balance? My ID is E12345"*
- 🎯 **Interview questions** — *"Generate interview questions for a Data Scientist"*
"""

EXAMPLES = [
    ["What are the details for employee E12345?"],
    ["Check the leave balance for employee E67890."],
    ["Generate interview questions for a Software Engineer."],
    ["What is our company's remote work policy?"],
    ["Generate interview questions for a Data Scientist."],
]

demo = gr.ChatInterface(
    fn=chat,
    title="HR Assistant",
    description=DESCRIPTION,
    examples=EXAMPLES,
    chatbot=gr.Chatbot(height=450),
    textbox=gr.Textbox(
        placeholder="e.g. What is my leave balance? My ID is E12345",
        container=False,
        scale=7,
    ),
)

if __name__ == "__main__":
    demo.launch(share=False)
