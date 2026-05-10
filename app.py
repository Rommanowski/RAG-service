import gradio as gr
from langchain.chains import RetrievalQA
from RAG import Handle_User_Input
from WebSearch import Search_Wrapper


with gr.Blocks() as interface:

    with gr.Column():
        with gr.Row():
            gr.Markdown("""# Ask the model about an Artist's tour, or provide this information.
            # Ask to add the document to the database if you wish to.""")
        with gr.Row():
            user_input = gr.Textbox(label='ask the model')
            service_response = gr.Textbox(label='service response')
        with gr.Row():
            btn1 = gr.Button("Process query")
            btn1.click(fn=Handle_User_Input, inputs=[user_input], outputs=[service_response])

    with gr.Column():
        with gr.Row():
            gr.Markdown('# Search the web about an artist\'s concert dates and locations.')
        with gr.Row():
            user_input = gr.Textbox(label='Artist name')
            service_response = gr.Textbox(label='web search result')
        with gr.Row():
            btn2 = gr.Button("Search web")
            btn2.click(fn=Search_Wrapper, inputs=[user_input], outputs=[service_response])

interface.launch()
