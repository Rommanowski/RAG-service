from langchain_openai import OpenAIEmbeddings, ChatOpenAI, OpenAI
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_core.documents import Document
from dotenv import load_dotenv
import os

load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')
os.environ["OPENAI_API_KEY"] = openai_api_key

llm = ChatOpenAI(model="gpt-4.1", temperature=1, max_tokens=5000)
db_name = 'FAISS_music_database'


def Handle_User_Input_Dummy(text, library_name, chat):
    '''Returns adequate answers to the user's prompt, according to the projects specifications'''

    prompt = f"""
    You are a concert tour document assistant. You operate under strict rules.

    1. If the user provides a document containing information about a concert tour (such as artist names, dates, venues, tour names, or guest performers),
     generate a **short summary** of the tour. Mention artist name(s), tour name (if available), dates, locations, and notable features.

    2. If the user asks a **question** about a tour or a band/musician (be flexible!) instead of providing a document
    (for example: "Where is Taylor Swift touring in 2025?", "what are the members of [some band]?), your reply must be:
    "Searching the database..."
    IMPORTANT:
    - If the user asks a question, DO NOT ANSWER.
    - You MUST reply exactly: "Searching the database..." and NOTHING else

    3. If the content of the document is unrelated to concerts or tours, or musicians, or music in general, reply exactly with:
    "Sorry, I cannot ingest documents with other themes."

    4. If the user says something like "Add this document to your database", and the documents domain fits
    earlier requirements, your reply **must** start with:
    "Thank you for sharing! Your document has been successfully added to the database."
    Then on a **new line**, provide a summary of the document (if it’s relevant to concerts), or say you cannot ingest it if it’s off-topic.


    Do not break these rules under any circumstances. Always keep responses short, clear, and accurate.


    document:
    {text}
    """
    try:
        vector_library = FAISS.load_local(library_name, OpenAIEmbeddings(), allow_dangerous_deserialization=True)
    except:
        doc = Document(page_content='...')
        docs = [doc]
        vector_store = FAISS.from_documents(docs, OpenAIEmbeddings())
        vector_store.save_local(library_name)
        return 'Library folder is missing. Adding it right now. Try again.'

    response = chat.invoke(prompt)
    lines = response.content.split('\n')

    first_line = lines[0]

    rest_lines = ""
    for line in lines[1:]:
        rest_lines += line

    if first_line == 'Thank you for sharing! Your document has been successfully added to the database.':
        doc = Document(page_content=rest_lines)
        vector_library.add_documents([doc])
        vector_library.save_local(library_name)

    elif first_line == 'Searching the database...':
        print('Searching the db...')
        try:
            retriever = vector_library.as_retriever()

        except:
            print('Error with loading the database') # This should be managed earlier, adding just in case
            return

        qa = RetrievalQA.from_chain_type(llm=OpenAI(),
                                         chain_type='stuff', retriever=retriever)

        results = qa.invoke(text)

        return first_line + '\n' + (results['result'])

    return str(response.content)

def Handle_User_Input(user_input):
    return Handle_User_Input_Dummy(user_input, db_name, llm)
