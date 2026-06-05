import gradio as gr
from agent.core import build_agent
from data.ingest import ingest

agent = build_agent()

# `thread_id` is a unique identifier for a given conversation.
config = {"configurable": {"thread_id": "1"}}

import re
from langchain_core.messages import ToolMessage

def chat_fn(message, history):
    history = history or []
    
    # Invoke the agent with the user's message
    response = agent.invoke(
        {"messages": 
         [{"role": "user", "content": message}]},
        config=config,
        )
    
    # Get the AI response content
    ai_content = response['messages'][-1].content
    
    # Update history for the chatbot
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": ai_content})
    
    # Extract citations
    citations = set()
    for message in response['messages']:
        if isinstance(message, ToolMessage):
             # Extract Source and Page using regex
            print(f"[DEBUG] ToolMessage Content: {message.content}")
            matches = re.findall(r"Source: (.*?), Page: (\w+)", message.content)
            print(f"[DEBUG] Matches found: {matches}")
            for source, page in matches:
                citations.add(f"- **{source}** (Page {page})")
    
    citation_text = "\n".join(citations) if citations else "No citations provided."
    print(f"[DEBUG] Final Citation Text: {citation_text}")

    return "", history, citation_text

with gr.Blocks() as demo:
    gr.Markdown("## 📄 Citation-Aware RAG Agent")

    chatbot = gr.Chatbot()
    msg = gr.Textbox(value="Hello", label="Ask a question")
    
    with gr.Accordion("Document Ingestion", open=True):
        upload_file = gr.File(label="Upload Document")
        ingest_btn = gr.Button("Ingest Document")
        ingest_status = gr.Textbox(label="Ingestion Status", interactive=False)

    def run_ingest(file_obj):
        if file_obj is None:
            return "No file uploaded."
        return ingest(file_obj.name)

    ingest_btn.click(run_ingest, inputs=[upload_file], outputs=[ingest_status])

    with gr.Accordion("Citations", open=False):
        citations = gr.Markdown("No citations yet.")

    msg.submit(chat_fn, inputs=[msg, chatbot], outputs=[msg, chatbot, citations])

demo.launch()
