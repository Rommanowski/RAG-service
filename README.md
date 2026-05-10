# 🎤 Concert Tour Intelligence Service (2025–2026)

This project implements a Python-based AI assistant designed to manage and retrieve information related to upcoming **concert tours in 2025–2026**. It allows users to **ingest** relevant documents (like tour plans, schedules, and venue notes), and then **ask questions** based strictly on the ingested data — using a Retrieval-Augmented Generation (RAG) system. Optionally, users can also trigger **live web search** for up-to-date artist tour information.

---

## ✨ Features

### 📄 Document Ingestion (RAG)
- Accepts plain text documents related to concerts.
- Validates document relevance (concert tours, artists, logistics).
- Summarizes accepted documents and stores them in a FAISS vector database.
- Rejects irrelevant documents politely.

### 🤖 Question Answering
- Answers user questions using only the ingested documents (RAG).
- No general knowledge or hallucinations — strictly grounded in provided data.
- Uses GPT-4.1 to generate concise and factual responses.

### 🌐 (Bonus) Web Search for Artists
- If the user types an artist's name, the assistant:
  - Validates that the name is a real artist.
  - Uses SerpAPI to search Google for recent tour details.
  - Summarizes findings (e.g., tour dates and locations).

### 🖥️ User Interface (via Gradio)
- Clean UI to input documents or queries.
- Separate panels for database-based QA and web search.

---


## 🚀 Getting Started


### 1. Setup Environment
```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### 2. Add Environment Variables

Create a `.env` file in the root directory with the following content:

```
OPENAI_API_KEY=your_openai_key_here
SERP_API_KEY=your_serpapi_key_here
```

> 🌐 `SERP_API_KEY` is only needed for optional web search.

### 3. Run the App
```bash
python app.py
```
Then, visit the Gradio UI in your browser (usually at `http://127.0.0.1:7860`).

---

## 🧠 How It Works

### 📝 Document Ingestion Flow
1. User inputs a document (e.g. "Add this tour plan to the database: ...").
2. The system:
   - Checks if it's music/concert related.
   - Summarizes relevant info (artists, venues, dates).
   - Adds it to a FAISS vector DB.
   - Returns a short confirmation and summary.
3. If the user does not wish the document to be added to the database, only the document's summary will be returned

### ❓ Asking a Question
1. User types a tour-related question.
2. System retrieves relevant docs from DB using semantic search.
3. LLM generates a grounded answer using only this data.

### 🌍 Optional: Artist Search Mode
1. User types just an artist's name.
2. System:
   - Validates if it’s a real artist.
   - Searches Google via SerpAPI.
   - Summarizes tour dates & locations.

---

## ✅ Example Usage

**Adding a document:**  
  
## -Asking the model a question (database is empty)  
  
![Screenshot from 2025-04-18 14-37-40](https://github.com/user-attachments/assets/ffff380d-910e-4d9d-ab4d-5a9eb1db25f4)


## -Providing the document, not asking about adding it to the database
![Screenshot from 2025-04-18 14-37-52](https://github.com/user-attachments/assets/2f883a3a-e080-4c43-a9a5-736901694f92)


## -Asking the question once again - still no answer
![Screenshot from 2025-04-18 14-38-07](https://github.com/user-attachments/assets/ef7ded24-b4b3-4dad-969c-872fe8774b78)


## -Providing the document again, but asking about adding it to the database
![Screenshot from 2025-04-18 14-38-32](https://github.com/user-attachments/assets/eb42176a-d02f-43c0-a43d-6997d5fd634d)


## -The model now uses the context and answers the question
![Screenshot from 2025-04-18 14-38-45](https://github.com/user-attachments/assets/ece4272c-b757-4ea0-bd8c-723873adb307)


## -Model does not ingest documents of differents themes
![Screenshot from 2025-04-18 14-39-23](https://github.com/user-attachments/assets/eb6173ee-c6a6-4b98-b0bf-4e9c42e43ce9)



![Screenshot from 2025-04-18 14-39-38](https://github.com/user-attachments/assets/739edb9b-d459-4a6b-acf6-f582a0890f04)


## Searching the web
![Screenshot from 2025-04-18 14-40-03](https://github.com/user-attachments/assets/ff56fe44-5673-4cce-9a49-91a1ed8b4b39)


![Screenshot from 2025-04-18 14-42-18](https://github.com/user-attachments/assets/940cb14d-cead-4337-93f9-e27880f1582f)


![Screenshot from 2025-04-18 14-42-36](https://github.com/user-attachments/assets/9bc78c9e-4fbd-4f1c-8582-d32d1ac5ec92)


![Screenshot from 2025-04-18 14-43-19](https://github.com/user-attachments/assets/f6702b8a-0cfb-43a1-9f61-da86cf75281b)



---

## 📌 Notes

- The app is strictly domain-limited to music-related documents.
- Unrelated documents will be politely rejected.
- GPT-4.1 is used via LangChain and OpenAI API.
- FAISS is used for semantic retrieval.

---

## 🧪 Tech Stack

- 🧠 OpenAI API
- 🔍 LangChain + FAISS
- 🛠️ Python
- 🌐 SerpAPI (web search)
- 🖼️ Gradio (UI)


